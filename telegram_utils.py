import requests
import cv2
import datetime

TOKEN = "xxx"  
CHAT_ID = "xxx"        
def kirim_notifikasi_api(frame_gambar):
    """
    Fungsi untuk mengirim foto ke Telegram secara otomatis
    """
    print(">> Mengirim notifikasi ke Telegram...")
    
    nama_file = "bukti_api.jpg"
    cv2.imwrite(nama_file, frame_gambar)
    
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    caption_pesan = f"⚠️ PERINGATAN DETEKSI API!\n\n🕒 Waktu: {waktu}\n📍 Lokasi: Kamera Demo Laptop"
    
    # 3. Kirim ke Server Telegram
    url_api = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
    
    try:
        with open(nama_file, 'rb') as file_gambar:
            # Kirim request POST
            response = requests.post(
                url_api, 
                data={'chat_id': CHAT_ID, 'caption': caption_pesan},
                files={'photo': file_gambar}
            )
            
        if response.status_code == 200:
            print(">> ✅ Sukses! Notifikasi terkirim.")
        else:
            print(f">> ❌ Gagal kirim. Error Telegram: {response.text}")
            
    except Exception as e:
        print(f">> ❌ Error koneksi: {e}")

    
if __name__ == "__main__":
    import numpy as np
    img_test = np.zeros((480, 640, 3), dtype=np.uint8)
    
    cv2.putText(img_test, "TESTING BOT", (100, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 3)
    
    kirim_notifikasi_api(img_test)