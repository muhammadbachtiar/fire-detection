import cv2
import time  # [BARU] Perlu import time untuk cooldown
from ultralytics import YOLO
# Pastikan file telegram_utils.py ada di folder yang sama
from telegram_utils import kirim_notifikasi_api

def main():
    # --- KONFIGURASI ---
    MODEL_PATH = 'best.pt'  # Ganti dengan path model Anda
    CONF_THRESHOLD = 0.6    # Batas minimal keyakinan (60%)
    COOLDOWN_SECONDS = 15   # [BARU] Jeda waktu antar notifikasi (detik)
    
    print(f"Sedang memuat model: {MODEL_PATH} ...")
    # Coba load model, handle error jika file tidak ada
    try:
        model = YOLO(MODEL_PATH)
    except Exception as e:
        print(f"Error load model: {e}")
        print("Pastikan file 'best.pt' ada di folder ini.")
        return

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("ERROR: Tidak bisa membuka webcam!")
        return

    # [BARU] Variabel untuk mencatat waktu terakhir kirim notif
    last_alert_time = 0 

    print("Sistem berjalan! Tekan 'q' untuk berhenti.")

    # --- LOOP UTAMA ---
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Gagal membaca frame kamera.")
            break

        # 1. Deteksi AI
        # conf=CONF_THRESHOLD: Filter otomatis dari YOLO biar yang rendah gak muncul
        results = model(frame, conf=CONF_THRESHOLD, verbose=False)

        # 2. Gambar Kotak (Visualisasi)
        annotated_frame = results[0].plot()

        # 3. Logika Cek Api & Kirim Notif
        # Kita cek apakah ada kotak deteksi di frame ini?
        if len(results[0].boxes) > 0:
            
            # Ambil waktu sekarang
            current_time = time.time()
            
            # Cek apakah masa cooldown sudah lewat?
            if (current_time - last_alert_time) > COOLDOWN_SECONDS:
                
                print(f"🔥 API TERDETEKSI! Mengirim notifikasi...")
                
                # Kirim ke Telegram (Memanggil fungsi dari file sebelah)
                try:
                    kirim_notifikasi_api(frame) 
                    print("✅ Notifikasi terkirim.")
                except Exception as e:
                    print(f"❌ Gagal kirim notif: {e}")
                
                # Update waktu terakhir kirim
                last_alert_time = current_time
            else:
                # Opsional: Info kalau lagi cooldown
                # print("Api terdeteksi, tapi masih cooldown...")
                pass

        # 4. Tampilkan Video
        cv2.imshow("Sistem Deteksi Api", annotated_frame)

        # 5. Keluar
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()