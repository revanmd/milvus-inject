import os
import json
import re
from pathlib import Path

def clean_title(title):
    """
    Membersihkan title dari simbol, special character, angka di awal, dan ubah ke huruf kecil
    """
    # Hapus simbol dan special character kecuali huruf, angka, dan spasi
    cleaned = re.sub(r'[^\w\s]', '', title)
    # Hapus angka di awal title (termasuk spasi setelah angka)
    cleaned = re.sub(r'^\d+\s*', '', cleaned)
    # Hapus spasi berlebih
    cleaned = re.sub(r'\s+', ' ', cleaned)
    # Hapus spasi di awal dan akhir
    cleaned = cleaned.strip()
    # Ubah ke huruf kecil
    cleaned = cleaned.lower()
    return cleaned

def clean_content(content):
    """
    Membersihkan content: ubah ke huruf kecil dan hilangkan double space
    """
    # Ubah seluruh content ke huruf kecil
    cleaned = content.lower()
    # Hapus spasi berlebih (double space, triple space, dll)
    cleaned = re.sub(r'\s+', ' ', cleaned)
    # Hapus spasi di awal dan akhir
    cleaned = cleaned.strip()
    return cleaned

def parse_markdown_file(file_path):
    """
    Parse markdown file dan ekstrak header utama beserta semua sub header dan contentnya
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    chunks = []
    current_chunk = None
    current_content = []
    chunk_counter = 1  # Counter untuk membuat ID unik
    
    for line in lines:
        line = line.strip()
        
        # Cek header utama (#)
        if line.startswith('# ') and not line.startswith('##') and not line.startswith('###'):
            # Simpan chunk sebelumnya jika ada
            if current_chunk:
                current_chunk['content'] = '\n'.join(current_content).strip()
                chunks.append(current_chunk)
            
            # Ambil title asli dan bersihkan
            original_title = line[2:].strip()
            cleaned_title = clean_title(original_title)
            
            # Buat media_id dari nama file
            media_id = os.path.basename(file_path).replace('.md', '')
            
            # Buat ID unik untuk chunk
            chunk_id = f"{media_id}_{chunk_counter}"
            chunk_counter += 1
            
            # Buat chunk baru untuk header utama
            current_chunk = {
                'chunk_id': chunk_id,
                'media_id': media_id,
                'title': cleaned_title,
                'content': ''
            }
            current_content = []
        
        # Jika sedang memproses chunk, tambahkan semua content (termasuk sub header)
        elif current_chunk:
            # Tambahkan sub header (## atau ###) dan content biasa
            if line.startswith('##') or line.startswith('###') or (line and not line.startswith('#')):
                # Bersihkan content tapi pertahankan struktur markdown
                if line.startswith('##') or line.startswith('###'):
                    # Untuk sub header, bersihkan hanya bagian setelah tanda #
                    header_part = line[:line.find(' ')]  # Ambil ## atau ###
                    content_part = line[line.find(' ')+1:]  # Ambil sisanya
                    cleaned_content = clean_content(content_part)
                    cleaned_line = header_part + ' ' + cleaned_content
                else:
                    # Untuk content biasa, bersihkan seluruhnya
                    cleaned_line = clean_content(line)
                current_content.append(cleaned_line)
    
    # Simpan chunk terakhir
    if current_chunk:
        raw_content = '\n'.join(current_content).strip()
        current_chunk['content'] = raw_content  # Sudah dibersihkan sebelumnya
        chunks.append(current_chunk)
    
    return chunks

def process_markdown_files(folder_path):
    """
    Proses semua file markdown dalam folder
    Dukung struktur: /media_extracted_part_2/{id}/txt/{id}.md
    """
    all_chunks = []
    
    # Cek apakah folder mengandung struktur media_extracted_part_2
    if "media_extracted_part_2" in folder_path:
        # Struktur baru: /media_extracted_part_2/{id}/txt/{id}.md
        base_path = Path(folder_path)
        # Cari semua folder ID
        for id_folder in base_path.iterdir():
            if id_folder.is_dir():
                txt_folder = id_folder / "txt"
                if txt_folder.exists():
                    # Cari file .md dengan nama yang sama dengan folder ID
                    md_file = txt_folder / f"{id_folder.name}.md"
                    if md_file.exists():
                        try:
                            chunks = parse_markdown_file(md_file)
                            all_chunks.extend(chunks)
                            print(f"Processed: {md_file} - Found {len(chunks)} chunks")
                        except Exception as e:
                            print(f"Error processing {md_file}: {str(e)}")
    else:
        # Struktur lama: file .md langsung di folder
        md_files = list(Path(folder_path).glob('*.md'))
        for md_file in md_files:
            try:
                chunks = parse_markdown_file(md_file)
                all_chunks.extend(chunks)
                print(f"Processed: {md_file.name} - Found {len(chunks)} chunks")
            except Exception as e:
                print(f"Error processing {md_file.name}: {str(e)}")
    
    return all_chunks

def save_to_json(data, output_file):
    """
    Simpan data ke file JSON
    """
    with open(output_file, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    print(f"Data saved to: {output_file}")

def main():
    # Folder input dan output - support kedua struktur
    input_folder = "media_extracted_part_2"  # Struktur baru: media_extracted_part_2/{id}/txt/{id}.md
    output_file = "chunks_output.json"
    
    # Jika folder media_extracted_part_2 tidak ada, gunakan sample_pdf
    if not os.path.exists(input_folder):
        input_folder = "sample_pdf"
        if not os.path.exists(input_folder):
            print(f"Error: Folder '{input_folder}' tidak ditemukan!")
            return
    
    print(f"Processing markdown files from: {input_folder}")
    
    # Proses file markdown
    chunks = process_markdown_files(input_folder)
    
    print(f"\nTotal chunks found: {len(chunks)}")
    
    # Tampilkan contoh normalisasi content
    if chunks:
        print("\nContoh normalisasi content:")
        sample_chunk = chunks[0]
        print(f"File: {sample_chunk['media_id']}")
        print(f"title: {sample_chunk['title']}")
        print(f"content (awal 200 karakter):")
        print(f"'{sample_chunk['content'][:200]}...'")
        print()
    
    # Simpan ke JSON
    save_to_json(chunks, output_file)
    
    # Tampilkan sample data
    if chunks:
        print("\nSample data (first chunk):")
        print(json.dumps(chunks[0], ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()