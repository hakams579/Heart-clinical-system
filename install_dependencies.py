import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return True
    except subprocess.CalledProcessError:
        return False

def main():
    print("Heart Treatment System - Dependency Installer")
    print("=" * 50)
    
    # List of required packages with fallback versions
    packages = [
        "flask==3.0.0",
        "flask-cors==4.0.0", 
        "pandas==2.1.4",
        "numpy==1.26.2",
        "scikit-learn==1.3.2"
    ]
    
    # Alternative packages if the above fail
    fallback_packages = [
        "flask",
        "flask-cors", 
        "pandas",
        "numpy",
        "scikit-learn"
    ]
    
    print("Installing required packages...")
    
    failed_packages = []
    
    # Try to install specific versions first
    for package in packages:
        print(f"\nInstalling {package}...")
        if install_package(package):
            print(f"✓ {package} installed successfully")
        else:
            print(f"✗ Failed to install {package}")
            failed_packages.append(package.split("==")[0])
    
    # Try fallback versions for failed packages
    if failed_packages:
        print(f"\nTrying fallback versions for failed packages...")
        for package in failed_packages:
            print(f"\nInstalling {package} (latest version)...")
            if install_package(package):
                print(f"✓ {package} installed successfully")
            else:
                print(f"✗ Failed to install {package}")
    
    print("\n" + "=" * 50)
    print("Installation complete!")
    print("=" * 50)
    
    # Test imports
    print("\nTesting imports...")
    try:
        import flask
        print("✓ Flask imported successfully")
    except ImportError:
        print("✗ Flask import failed")
    
    try:
        import pandas
        print("✓ Pandas imported successfully")
    except ImportError:
        print("✗ Pandas import failed")
    
    try:
        import numpy
        print("✓ Numpy imported successfully")
    except ImportError:
        print("✗ Numpy import failed")
    
    try:
        import sklearn
        print("✓ Scikit-learn imported successfully")
    except ImportError:
        print("✗ Scikit-learn import failed")
    
    print("\nNext steps:")
    print("1. Run: python simple_setup.py")
    print("2. Run: python simple_app.py")

if __name__ == "__main__":
    main()
