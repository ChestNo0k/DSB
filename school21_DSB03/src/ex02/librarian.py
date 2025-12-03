import sys
import subprocess

def check_environment():
    if not hasattr(sys, 'real_prefix') and (sys.prefix == sys.base_prefix):
        raise EnvironmentError("This script must be run inside a virtual environment.")

def install_libraries():
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])


def list_installed_libraries():
    result = subprocess.run([sys.executable, '-m', 'pip', 'list'], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError("Failed to get the list of installed packages.")
    lines = result.stdout.strip().split('\n')[2:]
    installed_packages = []
    for line in lines:
        package, version = line.split()[:2]
        installed_packages.append(f"{package}=={version}")
    installed_packages.sort()
    for package in installed_packages:
        print(package)
    with open('requirements.txt', 'w') as f:
        for package in installed_packages:
            f.write(package + '\n')
def main():
    check_environment()
    install_libraries()
    list_installed_libraries()

if __name__ == "__main__":
    main()