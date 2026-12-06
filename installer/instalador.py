#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import os, sys, subprocess, threading, queue, json, urllib.request, shutil, tempfile, zipfile, tarfile, hashlib, shlex, re
HOME=Path.home(); ROOT=HOME/'.local/share/larp-hybrid-full'; Q=queue.Queue()
REPO='ADARKSIDE007/LARP-Hybrid'
GAME='game_scarlett_master.exe'
def log(s): Q.put(('status',s))
def run(args, **kw):
    subprocess.run(args,check=True,**kw)
def assets(repo,tag):
    req=urllib.request.Request(f'https://api.github.com/repos/{repo}/releases/tags/{tag}',headers={'User-Agent':'LARP-Hybrid-Installer'})
    with urllib.request.urlopen(req,timeout=30) as r: return json.load(r)['assets']
def download(a,d):
    log('Baixando '+a['name']); p=d/Path(a['name']).name
    with urllib.request.urlopen(a['browser_download_url'],timeout=90) as r, p.open('wb') as f: shutil.copyfileobj(r,f)
    if p.stat().st_size!=a['size']: raise ValueError('Download incompleto: '+p.name)
    digest=a.get('digest')
    if digest and digest.startswith('sha256:') and sha(p)!=digest[7:]: raise ValueError('Integridade inválida: '+p.name)
    return p
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
def choose(items,pred):
    a=[x for x in items if pred(x['name'].lower())]
    if len(a)!=1: raise ValueError('Não foi possível identificar um pacote único: '+', '.join(x['name'] for x in a))
    return a[0]
def unzip(p,d):
    with zipfile.ZipFile(p) as z:
        for i in z.infolist():
            n=Path(i.filename)
            if n.is_absolute() or '..' in n.parts or (i.external_attr>>16)&0o170000==0o120000: raise ValueError('ZIP inseguro')
        z.extractall(d)
def game(p):
    p=Path(p)
    if not p.is_dir(): raise ValueError('Selecione a pasta do jogo.')
    a=[x for x in p.iterdir() if x.is_file() and x.name.lower()==GAME]
    if not a:
        for b,ds,fs in os.walk(p,followlinks=False):
            ds[:]=[d for d in ds if not d.startswith('.') and len(Path(b).relative_to(p).parts)<4]
            a.extend(Path(b)/f for f in fs if f.lower()==GAME)
            if len(a)>1:break
    if len(a)!=1: raise ValueError('Selecione uma pasta com exatamente um executável do jogo.')
    return a[0].resolve()
def windows_disks():
    data=json.loads(subprocess.check_output(['lsblk','-J','-p','-o','NAME,FSTYPE,LABEL,SIZE,MOUNTPOINTS,UUID'],text=True))
    def walk(nodes):
        for d in nodes:
            if (d.get('fstype') or '').lower() in ('ntfs','ntfs3'):
                yield d
            yield from walk(d.get('children',[]))
    return list(walk(data['blockdevices']))

def mount_windows(d):
    mounts=[x for x in d.get('mountpoints',[]) if x]
    if mounts:return mounts[0]
    run(['udisksctl','mount','-b',d['name'],'-o','ro'])
    for current in windows_disks():
        if current['name']==d['name']:
            mounts=[x for x in current.get('mountpoints',[]) if x]
            if mounts:return mounts[0]
    raise ValueError('Disco montado, mas caminho não encontrado.')

def scan():
    roots=[HOME/'Downloads',HOME/'Games',HOME/'Jogos',Path('/mnt'),Path('/media'),Path('/run/media')]
    out=[]
    for root in roots:
        if not root.is_dir(): continue
        for b,ds,fs in os.walk(root,followlinks=False):
            ds[:]=[x for x in ds if not x.startswith(('.', '$')) and x.lower() not in ('windows','appdata','programdata','system volume information') and len(Path(b).relative_to(root).parts)<7]
            if GAME in [x.lower() for x in fs]: out.append(str(Path(b)))
            if len(out)>=20:return out
    return list(dict.fromkeys(out))
def gpu_info():
    vendors=set()
    for card in Path('/sys/class/drm').glob('card[0-9]*'):
        try: vendors.add((card/'device/vendor').read_text().strip())
        except OSError: pass
    return vendors

def requirements():
    packages=['winetricks','cabextract','vulkan-tools','udisks2','xdg-user-dirs','pciutils','python3-tk','wine64','wine32:i386','libvulkan1','libvulkan1:i386']
    vendors=gpu_info()
    if vendors & {'0x1002','0x8086'} or not vendors:
        packages += ['mesa-vulkan-drivers','mesa-vulkan-drivers:i386','libgl1-mesa-dri','libgl1-mesa-dri:i386']
    packages += ['umu-launcher']
    return packages

def installed(package):
    r=subprocess.run(['dpkg-query','-W','-f=${Status}',package],capture_output=True,text=True)
    return r.returncode==0 and r.stdout.strip()=='install ok installed'

def prepare_system(update=False):
    if not shutil.which('apt-get') or not shutil.which('pkexec'):
        raise ValueError('Esta versão requer Linux Mint ou Ubuntu com autorização gráfica.')
    arch=subprocess.check_output(['dpkg','--print-foreign-architectures'],text=True).split()
    if 'i386' not in arch:
        log('Habilitando bibliotecas de 32 bits…');run(['pkexec','dpkg','--add-architecture','i386']);update=True
    packages=requirements()
    if shutil.which('umu-run'): packages.remove('umu-launcher')
    missing=[p for p in packages if not installed(p)]
    if missing or update:
        log('Atualizando catálogo de pacotes…');run(['pkexec','apt-get','update'])
        log('Preparando dependências e bibliotecas gráficas…')
        run(['pkexec','apt-get','install','-y',*(packages if update else missing)])
    if not shutil.which('umu-run'):raise ValueError('UMU indisponível. Instale pelo repositório oficial compatível com sua distribuição.')

def gpu_name():
    return ', '.join(n for v,n in [('0x1002','AMD Radeon'),('0x10de','NVIDIA'),('0x8086','Intel')] if v in gpu_info()) or 'GPU não identificada'

def install(folder,version):
    exe=game(folder)
    existing=ROOT.exists()
    if existing and not all((ROOT/x).is_file() for x in ('Larp/bin/larp.exe','Larp/linux/run.sh','linux.env')):
        raise ValueError('Instalação incompleta: arquivos essenciais ausentes. Nenhum arquivo foi apagado.')
    prepare_system()
    ROOT.parent.mkdir(parents=True,exist_ok=True)
    if not existing:
        with tempfile.TemporaryDirectory(dir=ROOT.parent) as td:
            t=Path(td); stage=t/'runtime'; stage.mkdir()
            base=assets('gamingwithhomie/larp','v1.1.2')
            a=choose(base,lambda n:n.endswith('.zip') and 'full' in n and ('linux' in n or 'proton' in n))
            unzip(download(a,t),t/'base')
            candidates=[p.parent.parent for p in (t/'base').rglob('run.sh') if p.parent.name=='linux' and (p.parent.parent/'bin/larp.exe').is_file()]
            if len(candidates)!=1: raise ValueError('Estrutura do LARP original inesperada.')
            shutil.move(str(candidates[0]),str(stage/'Larp'))
            aa=assets(REPO,version); name=f'LARP-Hybrid-{version}-Linux.zip'
            z=download(choose(aa,lambda n:n==name.lower()),t); c=download(choose(aa,lambda n:n==name.lower()+'.sha256'),t)
            expected=c.read_text().split()[0].lower()
            if not re.fullmatch('[0-9a-f]{64}',expected) or sha(z)!=expected: raise ValueError('SHA-256 do Hybrid inválido.')
            unzip(z,t/'hybrid'); new=list((t/'hybrid').rglob('larp.exe'))
            if len(new)!=1: raise ValueError('Executável Hybrid não encontrado.')
            original=stage/'Larp/bin/larp.exe'; shutil.copy2(original,original.with_name('larp-original-backup.exe')); shutil.copy2(new[0],original)
            pp=HOME/'.local/share/Steam/compatibilitytools.d/GE-Proton11-16-x86_64'
            if not (pp/'proton').is_file():
                aa=assets('GloriousEggroll/proton-ge-custom','GE-Proton11-16')
                a=choose(aa,lambda n:n.endswith('.tar.gz') and 'x86_64' in n); arc=download(a,t)
                checks=choose(aa,lambda n:n.endswith(('.sha512sum','.sha512')) and 'x86_64' in n)
                check=download(checks,t).read_text().split()[0].lower(); h=hashlib.sha512()
                with arc.open('rb') as f:
                    for b in iter(lambda:f.read(1048576),b''):h.update(b)
                if h.hexdigest()!=check:raise ValueError('SHA-512 do Proton inválido.')
                with tarfile.open(arc) as tf:tf.extractall(t/'proton',filter='data')
                ps=list((t/'proton').glob('*/proton'))
                if len(ps)!=1:raise ValueError('Estrutura Proton inesperada.')
                pp=ROOT/'Proton'; shutil.move(str(ps[0].parent),str(stage/'Proton'))
            env={'LARP_HOME':str(ROOT/'Data'),'PROTONPATH':str(pp),'LARP_LINUX_GPU':'auto','LARP_FRAME_RATE':'30','LARP_UPSCALER':'fsr','LARP_UPSCALER_SCALE':'0.75','LARP_FRAME_GENERATION':'2','LARP_FRAME_GENERATOR':'mvfg','LARP_RESOLUTION':'1920x1080','LARP_DISPLAY_MODE':'borderless','LARP_FSR_PATH':'Z:'+str(ROOT/'Larp/bin/fsr').replace('/','\\'),'LARP_ADAPTIVE_VRAM':'0'}
            (stage/'linux.env').write_text(''.join('export '+k+'='+shlex.quote(v)+'\n' for k,v in env.items()))
            (stage/'versao.txt').write_text(version)
            stage.rename(ROOT)
    for script in (ROOT/'Larp/linux').glob('*.sh'):
        script.chmod(script.stat().st_mode | 0o111)
    config=ROOT/'linux.env'
    lines=[line for line in config.read_text().splitlines() if not re.match(r'^\s*(export\s+)?LARP_GAME_EXE=',line)]
    config.write_text('\n'.join(lines)+'\nexport LARP_GAME_EXE='+shlex.quote(str(exe))+'\n')
    disk=None
    for d in windows_disks():
        for m in d.get('mountpoints',[]):
            if m and exe.is_relative_to(Path(m)) and d.get('uuid'):
                disk={'uuid':d['uuid'],'relative':str(exe.relative_to(Path(m)))}
    (ROOT/'jogo.json').write_text(json.dumps({'exe':str(exe),'disk':disk}))
    if Path(__file__).resolve() != (ROOT/'launcher.py').resolve():
        shutil.copy2(Path(__file__).resolve(),ROOT/'launcher.py')
    launch=ROOT/'iniciar.sh'
    launch.write_text('#!/bin/bash\nexec python3 '+shlex.quote(str(ROOT/'launcher.py'))+' --jogar\n')
    launch.chmod(0o755)
    log('Preparando Proton; pode demorar vários minutos…')
    with (ROOT/'instalacao.log').open('w') as f:
        run(['bash','linux/run.sh','--setup',str(exe)],cwd=ROOT/'Larp',env={**os.environ,'LARP_LINUX_CONFIG':str(ROOT/'linux.env'),'LARP_GAME_EXE':str(exe)},stdout=f,stderr=subprocess.STDOUT)
    (ROOT/'pronto').touch()
    Q.put(('done','Instalação concluída. Atalhos Jogar e Configurar criados.'))

def create_shortcuts():
    apps=HOME/'.local/share/applications'; apps.mkdir(parents=True,exist_ok=True)
    try:
        desktop=Path(subprocess.check_output(['xdg-user-dir','DESKTOP'],text=True).strip())
    except (OSError,subprocess.CalledProcessError):
        desktop=HOME/'Desktop'
    targets=[apps]
    if desktop != HOME and desktop.is_absolute():
        desktop.mkdir(parents=True,exist_ok=True)
        targets.append(desktop)
    for suffix,name,icon,command in [
        ('jogar','LARP Hybrid - Jogar','applications-games',[str(ROOT/'iniciar.sh')]),
        ('configurar','LARP Hybrid - Configurar','preferences-system',['python3',str(ROOT/'launcher.py')])]:
        def quote(arg):
            return '"'+arg.replace('\\','\\\\').replace('"','\\"').replace('%','%%').replace('$','\\$').replace('`','\\`')+'"'
        content='[Desktop Entry]\nType=Application\nName='+name+'\nIcon='+icon+'\nExec='+' '.join(map(quote,command))+'\nTerminal=false\nCategories=Game;\n'
        for target in targets:
            path=target/('larp-hybrid-'+suffix+'.desktop'); path.write_text(content); path.chmod(0o755)
            if target != apps and shutil.which('gio'):
                subprocess.run(['gio','set',str(path),'metadata::trusted','true'],check=False,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

class App:
    def __init__(self):
        self.w=tk.Tk(); self.w.title('LARP HYBRID | Launcher'); self.w.geometry('940x650'); self.w.minsize(760,600)
        bg='#10141d'; panel='#1b2330'; fg='#eef2f8'; muted='#a8b5c8'; accent='#a6e34b'
        self.w.configure(bg=bg); self.w.option_add('*Font','Sans 10')
        style=ttk.Style(self.w); style.theme_use('clam')
        style.configure('.',background=bg,foreground=fg,fieldbackground=panel,bordercolor=panel,lightcolor=panel,darkcolor=panel)
        style.configure('TButton',background=panel,foreground=fg,padding=12,borderwidth=0)
        style.map('TButton',background=[('active','#34445b')])
        style.configure('Accent.TButton',background=accent,foreground='#111820',font=('Sans',13,'bold'),padding=16)
        style.map('Accent.TButton',background=[('active','#c4f779'),('disabled','#52613c')])
        style.configure('TEntry',padding=10,insertcolor=fg);style.configure('TProgressbar',background=accent,troughcolor=panel)
        side=tk.Frame(self.w,bg=panel,width=205);side.pack(side='left',fill='y');side.pack_propagate(False)
        tk.Label(side,text='LARP\nHYBRID',bg=panel,fg=accent,font=('Sans',24,'bold'),justify='left').pack(anchor='w',padx=22,pady=30)
        tk.Label(side,text='FULL  /  V1.0',bg=panel,fg=muted).pack(anchor='w',padx=22)
        ttk.Button(side,text='Jogar',command=lambda:subprocess.Popen([sys.executable,str(Path(__file__).resolve()),'--jogar']) if (ROOT/'pronto').exists() else messagebox.showinfo('Jogar','Configure o jogo primeiro.')).pack(fill='x',padx=12,pady=(28,5))
        ttk.Button(side,text='Recriar atalhos',command=self.shortcuts).pack(fill='x',padx=12,pady=5)
        ttk.Button(side,text='Atualizar requisitos',command=self.update_system).pack(fill='x',padx=12,pady=5)
        ttk.Button(side,text='Drivers NVIDIA',command=self.nvidia).pack(fill='x',padx=12,pady=5)
        f=ttk.Frame(self.w,padding=28);f.pack(fill='both',expand=True)
        tk.Label(f,text='SUA BIBLIOTECA  /  LINUX',bg=bg,fg=accent,font=('Sans',10,'bold')).pack(anchor='w')
        tk.Label(f,text='Pronto para jogar.',bg=bg,fg=fg,font=('Sans',29,'bold')).pack(anchor='w',pady=(10,4))
        tk.Label(f,text=gpu_name()+'  •  Proton  •  Vulkan',bg=bg,fg=muted).pack(anchor='w',pady=(0,20))
        ttk.Label(f,text='LOCALIZAÇÃO DO JOGO',font=('Sans',10,'bold')).pack(anchor='w')
        self.path=tk.StringVar()
        if (ROOT/'jogo.json').is_file():
            try:self.path.set(str(Path(json.loads((ROOT/'jogo.json').read_text())['exe']).parent))
            except Exception:pass
        ttk.Entry(f,textvariable=self.path).pack(fill='x',pady=8)
        r=ttk.Frame(f);r.pack(fill='x');ttk.Button(r,text='Linux',command=self.pick).pack(side='left');ttk.Button(r,text='Windows',command=self.pick_windows).pack(side='left',padx=6);ttk.Button(r,text='Buscar nos discos',command=self.search).pack(side='left')
        self.version=tk.StringVar(value='v0.1.0');ttk.Checkbutton(f,text='Versão experimental v0.2.0 (nova instalação)',variable=self.version,onvalue='v0.2.0',offvalue='v0.1.0').pack(anchor='w',pady=16)
        self.btn=ttk.Button(f,style='Accent.TButton',text='REPARAR INSTALAÇÃO' if ROOT.exists() else 'INSTALAR E CONFIGURAR',command=self.start);self.btn.pack(fill='x')
        self.status=tk.StringVar(value='Use uma cópia do jogo obtida legalmente.');ttk.Label(f,textvariable=self.status,wraplength=480).pack(anchor='w',pady=12);self.bar=ttk.Progressbar(f,mode='indeterminate');self.bar.pack(fill='x');self.w.after(100,self.poll)
        self.w.after(300,self.detect_windows)
    def update_system(self):
        if getattr(self,'updating',False) or self.btn.instate(['disabled']):return
        if not messagebox.askyesno('Atualizar requisitos','Atualizar o catálogo APT e instalar/atualizar as bibliotecas necessárias dos repositórios configurados?'):return
        self.updating=True;self.btn.state(['disabled']);self.bar.start();self.w.protocol('WM_DELETE_WINDOW',lambda:messagebox.showinfo('Aguarde','Atualização em andamento.'))
        def work():
            try:prepare_system(True);Q.put(('system_done','Requisitos atualizados.'))
            except Exception as e:Q.put(('system_done','Falha: '+str(e)))
        threading.Thread(target=work,daemon=True).start()
    def nvidia(self):
        if '0x10de' not in gpu_info():messagebox.showinfo('Drivers','Nenhuma GPU NVIDIA detectada.');return
        for cmd in ('driver-manager','mintdrivers','software-properties-gtk'):
            if shutil.which(cmd):
                subprocess.Popen([cmd]+(['--open-tab=4'] if cmd=='software-properties-gtk' else []));return
        messagebox.showinfo('Drivers','Abra o gerenciador de drivers da distribuição para selecionar o driver NVIDIA recomendado.')
    def shortcuts(self):
        if not (ROOT/'pronto').is_file():
            messagebox.showinfo('Atalhos','Conclua a instalação primeiro.');return
        try:
            if Path(__file__).resolve() != (ROOT/'launcher.py').resolve():
                shutil.copy2(Path(__file__).resolve(),ROOT/'launcher.py')
            create_shortcuts()
            messagebox.showinfo('Atalhos','Atalhos recriados.')
        except Exception as e:messagebox.showerror('Atalhos',str(e))
    def detect_windows(self):
        try:
            if windows_disks():self.status.set("Disco Windows detectado. Clique em Procurar no Windows.")
        except Exception:pass
    def pick_windows(self):
        try: disks=windows_disks()
        except Exception as e:messagebox.showerror('Discos',str(e));return
        if not disks:messagebox.showinfo('Windows','Nenhuma partição NTFS acessível foi encontrada.');return
        win=tk.Toplevel(self.w);win.title('Escolha o disco do Windows');win.transient(self.w)
        def select(d):
            if not any(d.get('mountpoints',[])) and not messagebox.askyesno('Acessar disco','Montar esta partição em modo somente leitura?',parent=win):return
            try: root=Path(mount_windows(d))
            except Exception as e:messagebox.showerror('Disco',str(e)+'\nSe o Windows estiver hibernado ou protegido, desligue-o completamente ou desbloqueie o disco.',parent=win);return
            win.destroy()
            self.pick(str(root/'Users' if (root/'Users').is_dir() else root))
        for d in disks:
            label=f"{d.get('label') or 'Disco NTFS'} — {d['size']} ({d['name']})"
            ttk.Button(win,text=label,command=lambda d=d:select(d)).pack(fill='x',padx=16,pady=6)
    def pick(self, initial=None):
        p=filedialog.askdirectory(initialdir=initial or str(HOME),parent=self.w);
        if p:self.path.set(p)
    def search(self):
        self.status.set('Buscando nos discos montados…');threading.Thread(target=lambda:Q.put(('found',scan())),daemon=True).start()
    def start(self):
        p=self.path.get();v=self.version.get()
        try:game(p)
        except Exception as e:messagebox.showerror('Pasta',str(e));return
        if ROOT.exists():
            if not messagebox.askyesno('Reparar','Aproveitar os arquivos existentes e reparar a configuração? A versão instalada será mantida.'):return
        elif not messagebox.askyesno('Instalação','Baixar componentes das fontes oficiais e instalar dependências, se necessário?'):return
        self.btn.state(['disabled']);self.bar.start();self.w.protocol('WM_DELETE_WINDOW',lambda:messagebox.showinfo('Aguarde','Instalação em andamento.'))
        def work():
            try:install(p,v)
            except Exception as e:Q.put(('error',str(e)))
        threading.Thread(target=work,daemon=True).start()
    def poll(self):
        while not Q.empty():
            k,v=Q.get();self.status.set(v if isinstance(v,str) else 'Busca concluída.')
            if k=='found':
                if not v:messagebox.showinfo('Busca','Nenhuma pasta encontrada. Monte o disco no gerenciador de arquivos ou selecione manualmente.')
                else:
                    win=tk.Toplevel(self.w);win.title('Selecione o resultado')
                    for p in v:ttk.Button(win,text=p,command=lambda p=p:(self.path.set(p),win.destroy())).pack(fill='x')
            if k=='system_done':
                self.updating=False;self.bar.stop();self.btn.state(['!disabled']);self.w.protocol('WM_DELETE_WINDOW',self.w.destroy);messagebox.showinfo('Requisitos',v)
            if k in ('done','error'):
                self.bar.stop();self.btn.state(['!disabled']);self.w.protocol('WM_DELETE_WINDOW',self.w.destroy)
                if k=='error':messagebox.showerror('Instalação interrompida',v+'\nSe houver instalação parcial, consulte ~/.local/share/larp-hybrid-full/instalacao.log.')
                else:
                    try:
                        create_shortcuts()
                    except Exception as e:
                        messagebox.showwarning('Atalhos',str(e))
                    self.btn.configure(text='Jogar agora',command=lambda:subprocess.Popen([str(ROOT/'iniciar.sh')]))
                    messagebox.showinfo('Pronto',v)
        self.w.after(100,self.poll)
def launch_game():
    w=tk.Tk();w.withdraw()
    try:
        info=json.loads((ROOT/'jogo.json').read_text());exe=Path(info['exe']);disk=info.get('disk')
        if not exe.is_file() and disk:
            d=next((d for d in windows_disks() if d.get('uuid')==disk['uuid']),None)
            if d is None:raise ValueError('Disco do jogo não encontrado.')
            if not any(d.get('mountpoints',[])) and not messagebox.askyesno('Windows','Montar o disco do jogo em modo somente leitura?'):return
            exe=Path(mount_windows(d))/disk['relative']
        if not exe.is_file():raise ValueError('Pasta do jogo indisponível. Abra o instalador e selecione novamente.')
        with (ROOT/'launcher.log').open('a') as f:
            subprocess.Popen(['bash','linux/run.sh',str(exe)],cwd=ROOT/'Larp',env={**os.environ,'LARP_LINUX_CONFIG':str(ROOT/'linux.env'),'LARP_GAME_EXE':str(exe)},stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
    except Exception as e:messagebox.showerror('LARP Hybrid',str(e))
    finally:w.destroy()
if __name__=='__main__':
    if '--jogar' in sys.argv:launch_game()
    else:App().w.mainloop()
