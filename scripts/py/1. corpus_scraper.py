import urllib.request
import xml.etree.ElementTree as ET
import pandas as pd
import time
from datetime import datetime

def extract_arxiv_linguistics_corpus(total_records_to_scan=60000, batch_size=1000):
    """
    Queries the arXiv API for the cs.CL category, extracts titles/abstracts,
    and categorizes them based on the pre- and post-AI operational windows.
    """
    base_url = 'http://export.arxiv.org/api/query?'
    query = 'search_query=cat:cs.CL&sortBy=submittedDate&sortOrder=descending'
    extracted_data = []
    start = 0
    pre_start = datetime(2018, 6, 1)
    pre_end = datetime(2021, 11, 30)
    post_start = datetime(2022, 12, 1)
    post_end = datetime(2026, 5, 31)
    while start < total_records_to_scan:
        url = f"{base_url}{query}&start={start}&max_results={batch_size}"
        print(f"Requesting records {start} to {start + batch_size}...")
        try:
            response = urllib.request.urlopen(url)
            xml_feed = response.read()
        except Exception as e:
            print(f"Connection error: {e}. Retrying in 10 seconds...")
            time.sleep(10)
            continue
        root = ET.fromstring(xml_feed)
        ns = {'atom': 'http://www.w3.org/2005/Atom'}
        entries = root.findall('atom:entry', ns)
        
        if not entries:
            print("Extraction complete")
            break
        for entry in entries:
            published_str = entry.find('atom:published', ns).text
            pub_date = datetime.strptime(published_str[:10], '%Y-%m-%d')
            era = None
            if pre_start <= pub_date <= pre_end:
                era = 'Pre-AI'
            elif post_start <= pub_date <= post_end:
                era = 'Post-AI'
                
            if era:
                title = entry.find('atom:title', ns).text.strip().replace('\n', ' ')
                abstract = entry.find('atom:summary', ns).text.strip().replace('\n', ' ')
                arxiv_id = entry.find('atom:id', ns).text.split('/abs/')[-1]
                
                extracted_data.append({
                    'ArXiv_ID': arxiv_id,
                    'Date': published_str[:10],
                    'Title': title,
                    'Abstract': abstract,
                    'Era': era
                })
                
        start += batch_size
        time.sleep(3)
        
    return pd.DataFrame(extracted_data)

df_raw = extract_arxiv_linguistics_corpus()