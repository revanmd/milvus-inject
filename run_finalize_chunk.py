import json
import pandas as pd
import glob
import os

def merge_chunks_with_documents():
    """
    Menggabungkan data JSON dari folder output_chunks dengan CSV mapped_document
    berdasarkan media_id (JSON) dengan id_media (CSV)
    """
    
    # 1. Baca semua file JSON dari folder output_chunks
    json_files = glob.glob("output_chunks/*.json")
    all_chunks = []
    
    print(f"Membaca {len(json_files)} file JSON dari folder output_chunks...")
    
    for json_file in json_files:
        with open(json_file, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                if isinstance(data, list):
                    all_chunks.extend(data)
                else:
                    all_chunks.append(data)
            except json.JSONDecodeError as e:
                print(f"Error membaca {json_file}: {e}")
                continue
    
    print(f"Total chunks yang ditemukan: {len(all_chunks)}")
    
    if not all_chunks:
        print("Tidak ada data chunks yang ditemukan!")
        return
    
    # 2. Konversi data chunks ke DataFrame
    chunks_df = pd.DataFrame(all_chunks)
    
    # Pastikan kolom yang dibutuhkan ada
    required_cols = ['chunk_id', 'media_id', 'title', 'content']
    missing_cols = [col for col in required_cols if col not in chunks_df.columns]
    
    if missing_cols:
        print(f"Kolom yang hilang di data JSON: {missing_cols}")
        return
    
    # 3. Baca file CSV mapped_document
    csv_path = "eda/dataset/mapped_document.csv"
    try:
        documents_df = pd.read_csv(csv_path, delimiter=';')
        print(f"Berhasil membaca {len(documents_df)} baris dari {csv_path}")
    except FileNotFoundError:
        print(f"File {csv_path} tidak ditemukan!")
        return
    except Exception as e:
        print(f"Error membaca file CSV: {e}")
        return
    
    # 4. Join data berdasarkan media_id (chunks) dengan id_media (documents)
    # Konversi tipe data untuk memastikan join berhasil
    chunks_df['media_id'] = chunks_df['media_id'].astype(str)
    documents_df['id_media'] = documents_df['id_media'].astype(str)
    documents_df['id_document'] = documents_df['id_document'].astype(str)
    documents_df['created_by'] = documents_df['created_by'].astype(str)
    documents_df.rename(columns={'title': 'document_title'}, inplace=True)
    
    # Pilih kolom yang dibutuhkan dari documents_df
    doc_cols = ['id_media', 'id_document', 'document_title', 'mode', 'category', 'created_by']
    available_doc_cols = [col for col in doc_cols if col in documents_df.columns]
    
    if not available_doc_cols:
        print("Tidak ada kolom yang sesuai ditemukan di file CSV!")
        return
    
    # 5. Lakukan join
    merged_df = chunks_df.merge(
        documents_df[available_doc_cols], 
        left_on='media_id', 
        right_on='id_media', 
        how='left'
    )
    
    # 6. Pilih dan rename kolom sesuai output yang diinginkan
    output_columns = {
        'media_id': 'media_id',
        'id_document': 'document_id', 
        'document_title': 'document_title',
        'chunk_id': 'chunk_id',
        'title': 'chunk_title',
        'content': 'content',
        'category': 'category',
        'mode': 'mode',
        'created_by': 'created_by'
    }
    
    # Filter hanya kolom yang ada di merged_df
    final_columns = {k: v for k, v in output_columns.items() if k in merged_df.columns}
    
    if not final_columns:
        print("Tidak ada kolom yang sesuai untuk output!")
        return
    
    final_df = merged_df[list(final_columns.keys())].rename(columns=final_columns)
    
    # 7. Simpan hasil ke file CSV
    output_path = "finalized_chunks.csv"
    final_df.to_csv(output_path, index=False)
    
    print(f"\nProses selesai!")
    print(f"Total data yang berhasil digabungkan: {len(final_df)}")
    print(f"Data disimpan ke: {output_path}")
    
    # 8. Tampilkan preview data
    print("\nPreview 5 baris pertama:")
    print(final_df.head())
    
    # 9. Tampilkan info missing values
    print("\nInfo missing values:")
    missing_info = final_df.isnull().sum()
    if missing_info.any():
        print(missing_info[missing_info > 0])
    else:
        print("Tidak ada missing values")

if __name__ == "__main__":
    merge_chunks_with_documents()