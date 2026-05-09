import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder

def run_preprocessing(input_path, output_path):
    print("Memulai proses preprocessing otomatis...")
    
    # 1. Memuat Dataset
    try:
        df = pd.read_csv(input_path)
        print(f"[+] Dataset berhasil dimuat! Total baris: {df.shape[0]}, Total kolom: {df.shape[1]}")
    except FileNotFoundError:
        print("[-] Error: File dataset tidak ditemukan. Cek kembali nama folder dan filenya!")
        return

    # 2. Membersihkan Data (Menduplikasi dan Membuang Kolom Student_ID)
    df_clean = df.copy()
    if 'Student_ID' in df_clean.columns:
        df_clean = df_clean.drop('Student_ID', axis=1)
        print("[+] Kolom 'Student_ID' berhasil dibuang.")

    # 3. Label Encoding untuk kolom teks (kategorikal)
    categorical_cols = ['Major', 'Primary_AI_Tool', 'Main_Usage_Case', 'AI_Ethics_Concern']
    
    for col in categorical_cols:
        if col in df_clean.columns:
            le = LabelEncoder()
            df_clean[col] = le.fit_transform(df_clean[col])
            
    print("[+] Teks berhasil diubah menjadi angka (Label Encoding).")

    # 4. Menyimpan data yang sudah bersih
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df_clean.to_csv(output_path, index=False)
    
    print(f"[+] Preprocessing SELESAI! Data bersih disimpan di: {output_path}")
    return df_clean

if __name__ == "__main__":
    # Menentukan jalur data mentah dan data tujuan
    FILE_MENTAH = "../AI_Impact_dataset_raw/AI_Impact_Student_Life_2026.csv" # Tambah ../ di depannya
    FILE_BERSIH = "./AI_Impact_preprocessed.csv" # Hapus tulisan preprocessing/ karena sudah di dalam foldernya
    
    # Menjalankan fungsi utama
    run_preprocessing(FILE_MENTAH, FILE_BERSIH)