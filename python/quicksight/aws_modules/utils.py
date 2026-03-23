from importlib.metadata import version
from packaging import version as v
import sys
import subprocess


def update_packages(packages: list[str] = ["boto3"], versions: list[str] = ["1.39.4"]):
    try:
        for package, required_version in zip(packages, versions):
            installed_version = version(package)
            if v.parse(installed_version) < v.parse(required_version):
                print(f"Atualizando {package} para {required_version}...")

                # Instala ou atualiza o {package} para a versão desejada
                subprocess.check_call(
                    [
                        sys.executable,
                        "-m",
                        "pip",
                        "install",
                        "--quiet",
                        f"{package}=={required_version}",
                    ]
                )
                print(f"{package} atualizado para {required_version}")

            else:
                print(f"{package} já está atualizado para {installed_version}")

    except ImportError as e:
        print(f"Erro ao atualizar pacote: {e}")

