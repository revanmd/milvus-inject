import pandas as pd
import re
import html
from difflib import SequenceMatcher

def step1_remove_control_characters(text):
    """Step 1: Remove control characters & BOM"""
    if pd.isna(text):
        return text
    
    # Remove ASCII control characters (\x00 – \x08, \x0B, \x0C, \x0E – \x1F, \x7F)
    control_chars_pattern = r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]'
    text = re.sub(control_chars_pattern, '', text)
    
    # Remove invisible characters: BOM, zero-width space, zero-width joiner, zero-width non-joiner, replacement character
    invisible_chars = {
        '\uFEFF',  # BOM
        '\u200B',  # Zero-width space
        '\u200D',  # Zero-width joiner
        '\u200C',  # Zero-width non-joiner
        '\uFFFD',  # Replacement character
        '\u25A1',  # White square (□)
    }
    
    for char in invisible_chars:
        text = text.replace(char, '')
    
    # Also remove any other common box-drawing or special block characters
    text = re.sub(r'[\u2500-\u257F\u2580-\u259F]', '', text)
    
    return text

def step2_decode_html_entities(text):
    """Step 2: Decode HTML entities"""
    if pd.isna(text):
        return text
    
    # Decode all HTML entities
    text = html.unescape(text)
    
    # Replace &nbsp; with regular space
    text = text.replace('\u00A0', ' ')  # &nbsp; is \u00A0 in Unicode
    
    return text

def step3_strip_html_xml_tags(text):
    """Step 3: Strip HTML/XML tags"""
    if pd.isna(text):
        return text
    
    # Replace HTML/XML tags with single space
    text = re.sub(r'<[^>]+>', ' ', text)
    
    return text

def step4_replace_special_characters(text):
    """Step 4: Replace special contextual characters"""
    if pd.isna(text):
        return text
    
    # Replace \n, \r, \t with space
    text = re.sub(r'[\n\r\t]', ' ', text)
    
    # Replace ; with . and space
    text = text.replace(';', '. ')
    
    # Replace | with space
    text = text.replace('|', ' ')
    
    # Replace / with space
    text = text.replace('/', ' ')
    
    # Remove \, `, ~, ^ directly
    text = re.sub(r'[\\`~^]', '', text)
    
    return text

def step5_replace_symbols_to_words(text):
    """Step 5: Replace symbols to words"""
    if pd.isna(text):
        return text
    
    # Replace & with 'dan'
    text = text.replace('&', 'dan')
    
    # Replace + with 'dan'
    text = text.replace('+', 'dan')
    
    return text

def step6_remove_unnecessary_characters(text):
    """Step 6: Remove unnecessary markup and template characters"""
    if pd.isna(text):
        return text
    
    # Remove markup and template characters while preserving meaningful punctuation
    # Remove: * _ # @ { } [ ] < >
    text = re.sub(r'[*_#@{}\[\]<>]', '', text)
    
    return text

def step7_collapse_multiple_spaces(text):
    """Step 7: Collapse multiple spaces"""
    if pd.isna(text):
        return text
    
    # Replace two or more consecutive spaces with single space
    text = re.sub(r'\s{2,}', ' ', text)
    
    return text

def step8_trim(text):
    """Step 8: Trim leading and trailing spaces"""
    if pd.isna(text):
        return text
    
    return text.strip()

def comprehensive_clean_text(text):
    """Apply all 8 steps in sequence"""
    if pd.isna(text):
        return text
    
    # Apply all steps in order
    text = step1_remove_control_characters(text)
    text = step2_decode_html_entities(text)
    text = step3_strip_html_xml_tags(text)
    text = step4_replace_special_characters(text)
    text = step5_replace_symbols_to_words(text)
    text = step6_remove_unnecessary_characters(text)
    text = step7_collapse_multiple_spaces(text)
    text = step8_trim(text)
    
    return text

def is_empty_content(content):
    """Check if content is empty or only contains whitespace/images"""
    if pd.isna(content):
        return True
    
    # Remove image tags and check if remaining text is empty
    text_only = re.sub(r'!\[.*?\]\(images/[^)]+\)', '', content)
    text_only = text_only.strip()
    
    return len(text_only) == 0


def is_halaman(title):
    """Check if title is related to 'halaman' using fuzzy matching"""
    if pd.isna(title):
        return False
    
    title_lower = title.lower().strip()
    halaman_variants = [
        'halaman',
        'laman',  # Common typo
        'haIaman',  # Common typo
        'halam an',  # Common typo
    ]
    
    # Use fuzzy matching with threshold
    for variant in halaman_variants:
        similarity = SequenceMatcher(None, title_lower, variant).ratio()
        if similarity >= 0.8:  # 80% similarity threshold
            return True
    
    # Also check if title contains 'halaman'
    if 'halaman' in title_lower:
        return True
    
    return False

def is_daftar_isi(title):
    """Check if title is related to 'daftar isi' using fuzzy matching"""
    if pd.isna(title):
        return False
    
    title_lower = title.lower().strip()
    daftar_isi_variants = [
        'daftar isi',
        'daftar lsi',  # Common typo
        'daftar 1si',  # Common typo
        'daffar isi',  # Common typo
        'daftarisi',   # No space
        'daftar: isi', # With colon
        'isi',         # Just 'isi'
    ]
    
    # Use fuzzy matching with threshold
    for variant in daftar_isi_variants:
        similarity = SequenceMatcher(None, title_lower, variant).ratio()
        if similarity >= 0.8:  # 80% similarity threshold
            return True
    
    # Also check if title contains 'daftar' and 'isi' separately
    if 'daftar' in title_lower and 'isi' in title_lower:
        return True
    
    return False

def clean_csv_file(input_file, output_file):
    """Main function to clean the CSV file"""
    print(f"Reading CSV file: {input_file}")
    df = pd.read_csv(input_file)
    df = df.dropna(subset=['document_id', 'created_by'])
    df['document_id'] = df['document_id'].astype(int)
    df['chunk_id'] = df['chunk_id'].astype(str)
    df['created_by'] = df['created_by'].astype(int)
    
    print(f"Original dataset size: {len(df)} rows")
    
    # Step 1: Remove rows with empty content
    print("Step 1: Filtering empty content...")
    df['is_empty'] = df['content'].apply(is_empty_content)
    df_cleaned = df[~df['is_empty']].copy()
    removed_empty = len(df) - len(df_cleaned)
    print(f"Removed {removed_empty} rows with empty content")
    
    # Step 2: Remove rows with 'daftar isi' titles
    print("Step 2.1: Filtering 'daftar isi' titles...")
    df_cleaned['is_daftar_isi'] = df_cleaned['chunk_title'].apply(is_daftar_isi)
    df_cleaned = df_cleaned[~df_cleaned['is_daftar_isi']].copy()
    removed_daftar_isi = len(df) - removed_empty - len(df_cleaned)
    print(f"Removed {removed_daftar_isi} rows with 'daftar isi' titles")

    # Step 2: Remove rows with 'halaman' titles
    print("Step 2.2: Filtering 'halaman' titles...")
    df_cleaned['is_halaman'] = df_cleaned['chunk_title'].apply(is_halaman)
    df_cleaned = df_cleaned[~df_cleaned['is_halaman']].copy()
    removed_halaman = len(df) - removed_empty - len(df_cleaned)
    print(f"Removed {removed_halaman} rows with 'halaman' titles")
    
    # Step 3: Apply comprehensive text cleaning
    print("Step 3: Applying comprehensive text cleaning (8 steps)...")
    df_cleaned['content_cleaned'] = df_cleaned['content'].apply(comprehensive_clean_text)
    
    # Remove temporary columns
    df_cleaned = df_cleaned.drop(['is_empty', 'is_daftar_isi', 'is_halaman'], axis=1)
    
    # Replace original content with cleaned content
    df_cleaned['content'] = df_cleaned['content_cleaned']
    df_cleaned = df_cleaned.drop('content_cleaned', axis=1)
    
    print(f"Final dataset size: {len(df_cleaned)} rows")
    print(f"Total removed: {len(df) - len(df_cleaned)} rows")
    
    # Save cleaned data
    print(f"Saving cleaned data to: {output_file}")
    df_cleaned.to_csv(output_file, index=False)
    
    return df_cleaned

def main():
    input_file = "d:/pusri/2026/ai-pims/output_final_chunks/finalized_chunks.csv"
    output_file = "d:/pusri/2026/ai-pims/output_final_chunks/finalized_chunks_cleaned.csv"
    
    try:
        cleaned_df = clean_csv_file(input_file, output_file)
        print("\nCleaning completed successfully!")
        
        # Show some statistics
        print(f"\nCleaning Statistics:")
        print(f"- Original rows: {len(pd.read_csv(input_file))}")
        print(f"- Cleaned rows: {len(cleaned_df)}")
        print(f"- Removed rows: {len(pd.read_csv(input_file)) - len(cleaned_df)}")
        
    except Exception as e:
        print(f"Error during cleaning: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())