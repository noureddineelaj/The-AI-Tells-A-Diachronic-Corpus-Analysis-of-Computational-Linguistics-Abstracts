
pre_ai_pool = df_raw[df_raw['Era'] == 'Pre-AI']
post_ai_pool = df_raw[df_raw['Era'] == 'Post-AI']
print(f"Harvested: Pre-AI={len(pre_ai_pool)} | Post-AI={len(post_ai_pool)}")
target_size = 22349
balanced_pre = pre_ai_pool.sample(n=target_size, random_state=42)
balanced_post = post_ai_pool.sample(n=target_size, random_state=42)
for idx, row in balanced_pre.iterrows():
    with open(f"./corpus_pre_ai/{row['ArXiv_ID']}.txt", "w", encoding="utf-8") as f:
        f.write(f"{row['Title']}\n{row['Abstract']}")
for idx, row in balanced_post.iterrows():
    with open(f"./corpus_post_ai/{row['ArXiv_ID']}.txt", "w", encoding="utf-8") as f:
        f.write(f"{row['Title']}\n{row['Abstract']}")