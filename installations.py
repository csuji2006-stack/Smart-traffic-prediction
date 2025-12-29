"""
🚦 SMART TRAFFIC DASHBOARD - AUTO-INSTALLER
📦 Installs ALL dependencies with ONE import command
📦 Copy → Paste → Run = ZERO MANUAL STEPS
"""

import subprocess
import sys
import importlib.util

# ALL IMPORTS REQUIRED FOR PROJECT 4 (Smart Traffic Prediction)
ALL_IMPORTS = [
    "streamlit",
    "pandas", 
    "numpy",
    "scikit-learn",
    "plotly",
    "plotly.express",
    "sklearn.linear_model",
    "sklearn.preprocessing",
    "threading",
    "queue",
    "datetime"
]

def install_package(package_name):
    """Install single package quietly"""
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            package_name, "--quiet", "--no-warn-script-location"
        ])
        print(f"✅ INSTALLED: {package_name}")
        return True
    except Exception as e:
        print(f"❌ FAILED: {package_name} - {e}")
        return False

def auto_install_all():
    """Install ALL required packages"""
    print("🚀 *STARTING AUTO-INSTALLER FOR SMART TRAFFIC DASHBOARD*")
    print("=" * 60)
    
    success_count = 0
    for pkg in ALL_IMPORTS:
        pkg_name = pkg.split('.')[0]  # Get main package name
        if importlib.util.find_spec(pkg_name) is None:
            print(f"📦 Installing {pkg_name}...")
            if install_package(pkg_name):
                success_count += 1
        else:
            print(f"✅ ALREADY INSTALLED: {pkg_name}")
    
    print("=" * 60)
    print(f"🎉 *INSTALLATION COMPLETE!* {success_count}/{len(ALL_IMPORTS)} packages ready")
    print("🔗 Run: streamlit run traffic_dashboard.py")
    return success_count == len(ALL_IMPORTS)

# RUN INSTALLER
if __name__ == "_main_":
    success = auto_install_all()
    if success:
        print("*READY TO LAUNCH DASHBOARD!*")
        print("👉 Save dashboard code → streamlit run traffic_dashboard.py")
    else:
        print("*Some packages failed. Run manually:*")
        print("pip install streamlit pandas numpy scikit-learn plotly")