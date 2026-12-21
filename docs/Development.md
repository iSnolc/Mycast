# Mycast Development

On windows and Linux, we use **pystray**  to add menubar icon support, and use **pyinstaller** to package application.
We use **rumps** and **py2app** on MacOS which have better performance and smaller package size.


## Development under MacOS

### 1. download mpv

```shell
wget https://laboratory.stolendata.net/~djinn/mpv_osx/mpv-latest.tar.gz
mkdir -p bin && tar --strip-components 2 -C bin -xzvf mpv-latest.tar.gz mpv.app/Contents/MacOS
```

### 2. debug

```shell
pip install -r requirements/darwin.txt
python Mycast.py
```

### 3. package

```shell
pip install py2app
pip install setuptools==44.0.0 # try this if you cannot run Mycast.app
python setup_py2app.py py2app --arch=x86_64
cp -R bin dist/Mycast.app/Contents/Resources/
open dist
```


## Development under Windows

### 1. download mpv

```powershell
$client = new-object System.Net.WebClient
$client.DownloadFile('https://nchc.dl.sourceforge.net/project/mpv-player-windows/stable/mpv-0.33.0-x86_64.7z','mpv.7z')
7z x -obin mpv.7z *.exe
```

### 2. debug

```powershell
pip install -r requirements/common.txt
python Mycast.py
```

### 3. package

```powershell
pip install pyinstaller
pyinstaller --noconfirm -F -w --name Mycast --additional-hooks-dir=. --hidden-import win32api --hidden-import win32con --add-data "mycast/.version;." --add-data "mycast/xml;mycast/xml" --add-data "mycast/assets;mycast/assets" --add-data "i18n;i18n" --add-binary "bin/mpv.exe;bin" --icon "mycast/assets/icon.ico" Mycast.py
```


## Development under Linux (example: Ubuntu)

### 1. install mpv

```shell
sudo apt install mpv
```

### 2. debug

```shell
pip install -r requirements/common.txt
python Mycast.py
# if there is something wrong, try this:
export PYSTRAY_BACKEND=gtk && python3 Mycast.py
```

Tips: Make sure you can use **gi**:

```
$ python3
Python 3.7.10 (default, Jun  3 2021, 17:51:26)
Type "help", "copyright", "credits" or "license" for more information.
>>> import gi
>>>
```

if there is something wrong, try: **sudo apt-get install python3-gi**

if you use conda, check this https://stackoverflow.com/a/40303128

For details of GUI support, please refer to: https://pystray.readthedocs.io/en/latest/usage.html#selecting-a-backend


### 3. package

```shell
# build binary
pip install pyinstaller
pyinstaller --noconfirm -F -w --name Mycast --additional-hooks-dir=. --add-data="mycast/.version:." --add-data="mycast/xml:mycast/xml" --add-data="i18n:i18n" --add-data="mycast/assets:mycast/assets" Mycast.py
# build deb
VERSION="$(cat mycast/.version)"
mkdir -p dist/DEBIAN
mkdir -p dist/usr/bin
mkdir -p dist/usr/share/applications
mkdir -p dist/usr/share/icons
echo -e "Package: mycast\nVersion: ${VERSION}\nArchitecture: amd64\nMaintainer: iSnolc\nDescription: DLNA Media Renderer\nDepends: mpv" > dist/DEBIAN/control
echo -e "[Desktop Entry]\nName=Mycast\nComment=DLNA Media Renderer\nExec=/usr/bin/mycast\nIcon=/usr/share/icons/Mycast.png\nTerminal=false\nType=Application\nCategories=Video" > dist/usr/share/applications/mycast.desktop
mv dist/Mycast dist/usr/bin/mycast
cp mycast/assets/icon.png dist/usr/share/icons/Mycast.png
dpkg -b dist Mycast-v${VERSION}.deb
```


### 4. build with docker (Thanks to **cdrx/docker-pyinstaller**)

Not sure whether it can run normally, used to add support for older versions of Linux.


```shell
cp requirements/common.txt requirements.txt
docker run \
  --env PYPI_INDEX_URL="https://pypi.tuna.tsinghua.edu.cn/simple" \
  --env PYPI_URL="https://pypi.tuna.tsinghua.edu.cn" \
  --rm -v "$(pwd):/src/" xfangfang/pyinstaller-linux:python3 \
    'pip install --upgrade pip &&\
    pip install --no-use-pep517 --upgrade pyinstaller &&\
    pyinstaller --noconfirm -F -w \
      --additional-hooks-dir=. \
      --add-data="mycast/.version:." \
      --add-data="mycast/xml:mycast/xml" \
      --add-data="i18n:i18n" \
      --add-data="mycast/assets:mycast/assets" \
    Mycast.py'
```

## Configuration directory

Open the active folder with **Setting → Open Config Directory**. Mycast stores settings in `mycast_setting.json` and writes logs to `mycast.log`.

- Windows uses `%LOCALAPPDATA%\xfangfang\Mycast`.
- macOS uses `~/Library/Application Support/Mycast`.
- Linux uses `$XDG_CONFIG_HOME/Mycast` or `~/.config/Mycast` by default.
