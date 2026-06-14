# Google Colab Build Script — CustomApp
# 1. Go to colab.research.google.com
# 2. Upload this file via File > Upload notebook, OR paste cells manually
# 3. Runtime > Run All

# ── Cell 1: Install system dependencies ──
import subprocess
subprocess.run(['apt-get','update','-qq'], check=True)
subprocess.run([
    'apt-get','install','-y','-qq',
    'build-essential','ccache','libssl-dev','libffi-dev',
    'libsqlite3-dev','zlib1g-dev','openjdk-17-jdk',
    'autoconf','libtool','pkg-config',
], check=True)

# ── Cell 2: Install Buildozer ──
subprocess.run(['pip','install','buildozer','python-for-android','cython','-q'], check=True)
print("✅ Buildozer installed")

# ── Cell 3: Upload project ZIP ──
from google.colab import files
print("Upload the file: CustomApp_CloudBuild.zip")
uploaded = files.upload()

# ── Cell 4: Extract & build ──
import zipfile, os
with zipfile.ZipFile('CustomApp_CloudBuild.zip') as zf:
    zf.extractall('build/')
os.chdir(f'build/CustomApp')
print("Building APK — this takes 10-20 minutes...")
result = subprocess.run(['buildozer','android','debug'], capture_output=False)
print("Exit code:", result.returncode)

# ── Cell 5: Download APK ──
import glob
apks = glob.glob('bin/*.apk')
if apks:
    apk = apks[0]
    size_mb = os.path.getsize(apk) / 1048576
    print(f"✅ APK ready: {apk} ({size_mb:.1f} MB)")
    files.download(apk)
else:
    print("❌ Build failed — check output above for errors")
