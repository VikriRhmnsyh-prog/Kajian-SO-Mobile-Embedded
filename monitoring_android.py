import subprocess

def jalankan_perintah(perintah):
    hasil = subprocess.run(
        perintah,
        shell=True,
        capture_output=True,
        text=True
    )
    return hasil.stdout.strip()

print("=== MONITORING SISTEM ANDROID ===")

data = {
    "Merek HP": "adb shell getprop ro.product.brand",
    "Model HP": "adb shell getprop ro.product.model",
    "Versi Android": "adb shell getprop ro.build.version.release",
    "API Level": "adb shell getprop ro.build.version.sdk",
    "Informasi RAM": "adb shell cat /proc/meminfo",
    "Jumlah CPU": "adb shell grep -c processor /proc/cpuinfo",
    "Informasi Baterai": "adb shell dumpsys battery",
    "Penyimpanan": "adb shell df -h /data",
}

for judul, perintah in data.items():
    print(f"\\n--- {judul} ---")
    print(jalankan_perintah(perintah))
