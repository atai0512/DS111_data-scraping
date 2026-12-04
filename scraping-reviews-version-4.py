import json
import os
import argparse
import pandas as pd
import csv
import requests
import time
import random
from datetime import datetime

fields = ["reviewRateId", "boughtDate", "reviewContent", "reviewTime", "buyerId", "buyerName", "rating", "likeCount", "skuInfo"]

parser = argparse.ArgumentParser()
parser.add_argument("--file", type=str, required=True, help="File Path")
args = parser.parse_args()


folder = args.file.split("\\")[-1].split(".")[0]
full_folder = f"data/reviews/{folder}"
# print(full_folder)

try:
    os.mkdir(full_folder)
    print(f"{datetime.now().replace(microsecond=0)}: Đã tạo folder {full_folder}")
except:
    print(f"{datetime.now().replace(microsecond=0)}: Folder {full_folder} đã tồn tại")

data = pd.read_csv(args.file)
nids = data["nid"].to_list()
# nid = nids[0]

cookies = {
    'client_type': 'desktop',
    'lwrid': 'AgGiEu7obgfIVEjcmdaOX39uI7gs',
    'lzd_cid': '97d15dfd-070a-42f3-8feb-51f55d167163',
    't_fv': '1795613986606',
    't_uid': 'ZhU8iMvoo4ojRmOtYi4bM9RVzo8JCPaJ',
    'cna': 'JNONIwuL/lsCASpxEs1yYKwY',
    'undefined_click_time': '1795613987372',
    '_gcl_au': '1.1.253361895.1795613988',
    '_ga': 'GA1.2.1282623157.1795613994',
    'hng': 'VN|vi|VND|704',
    '_uetvid': 'e67eb0a0edef11f1bd5c7733f0291337',
    '_ga_3V5EYPLJ14': 'GS2.2.s1796173361$o7$g1$t1796178140$j60$l0$h0',
    'lwrtk': 'AAIEaxBPR/Mlp8dH5mKt6FMEwt47tmFKws0RMywcwKfP9cfNjI4PTgQ=',
    '_m_h5_tk': '830df4c3a50bab230700942c69783b2b_1796214025820',
    '_m_h5_tk_enc': 'd6ff3c6487170a06b1202dfe0b0d11e7',
    'isg': 'BDEx-dHW_tC1AFLSZtLaMFtWQL3LHqWQhMStjRNGufhjOlGMX2_tYN4WWNZc8j3I',
    'epssw': '14*Zd0X-N_DDyD0VWz1F_pxphJ08uSX3WODDuSb8S9YSTZopzDDSDSxpl8Ii_Px_A2qw8dLYoq8oX4Rd7S5MsEvbzWbFjG331BElRKw5b_PYhNKTgWuvk11J1IBYIO-C7SJrX28202ODPDdtD68lU3czktXYl-OYjACXH4KGEG-Px25DDS5Ys9UW6PcHzRorKzqSzSswG8SehvhDV-Nh3psplAxP7v0C0g_S5-XAXpZDSU3oo82MaEoh3wzDF2GMZX8oZ76WFxpCf2w2qCHfIFciwQIoOAZSZl7bxqKP5bAG5Z6J6vMUWDDr46VtxiNMKcr6R3OPYCStxI4Wf2F6d0-Pf2PP5TlcJ38C5jz',
    'x5sec': '7b22617365727665722d6c617a6164613b33223a22307c434e367179646747454d2b6f6f2b4d424d49715a6d6666372f2f2f2f2f77453d222c22733b32223a2266656136363532313061323634343534227d',
    'tfstk': 'gOmnRUZh12zQ8yATWcZBZRTGJx89AkZS4bI8wuFy75P_J9HrwuYrwjJQz8H-sfDSg7FUyp_yqjHbTXpQwPIonX0d9bgLa8PZ5BOBAHwrqjg6OBtBAfDrHfhuPpN8a7c-U2p9DnHIduZzqIKvDlWBSKhhz7zyURy0EdeFjusZcuZyMIQO4yt0VXwlR3GEQd28e_SraWzwI8yu4MzPYN5a15rzUwzFbAy0hwWF4bkwI8NaaurralJgFjHJ8Wirbc8QMpqMVJFijJ43gAx14g2dDyPqL5jyac2HNSkUsgS8M-Lz6ADptiMTA0l0HXKNxjDrh4ziq1R0NcDZY4k1tdrmIV3Y-VAFq5nLErrzSTSrIlV_k0r2012s7v3rAXXl4JiKDzVbSLS7yloYuqlhFKMaY8l7l0dfAWkrhmgYmHfbKVk0jgrG7ZrRDgwwec75Pyy_ISHYa-tLX2zZ6dvGuLaUCJNvIdb5Pyy_ISpMIZ8Q8RwQM',
    'lzd_sid': '13e4128ca06dbc09a7e2159a6b083ca4',
    '_tb_token_': 'e9b5bffb3daa3',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://my.lazada.vn//pdp/review/getReviewList/_____tmd_____/punish?x5secdata=xf4wDKvZoqR-VKXVpywPC-uWwLIUlygquGgj1OLrArywr5FQQoOvVNQH4d11sXvbMzpcNk9SCvF3SHM5D0KOt2u_Nlhl9SScbcNszwKQj8JJ7D0QPKvXf_tqNzmTVXwvIxH546o3C5YlVEDHLdjuh1XuYXNwdkQgqhcmPzS4RDimoXcUoUVnf0nnquGThPf7AYukLz4L20_roI-MgwPFcPYYHg57Bn3qI1yGWqqLEk4arJ2oog1BjEq1NNxbvm8TAi1H4XByiHlYT2of3DRDTE2UaMt2UWM9-EU401WuwkjdSrM0goaSPNC_GQONWWFrHIhhCN15TKIA78yYj0n4Hf2JX4iKDK4U0KI6Ti851U1_5Unm3G6S1bj1_FerPbBUCkgpPPOuVxQWEF9K7O9xi6P-_He9w6v4CIiGiB62bvb8wnj6ju_tb8T9Y2a9U7ehjfTCmzn9dn3MEf5GrawX940ekopdSHq-LK2odqpsyVubMHSJzsmVBTkOyX9eyobrcX7AHS4qFXh78RS5Moa3Zf4n9qrsp93zthIZHuA3tJxWw05zaiXxznU9E_89Xil69u__bx__my.lazada.vn%2fpdp%2freview%2fgetReviewList&x5step=1',
    'sec-ch-ua': '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36',
    # 'cookie': 'client_type=desktop; lwrid=AgGiEu7obgfIVEjcmdaOX39uI7gs; lzd_cid=97d15dfd-070a-42f3-8feb-51f55d167163; t_fv=1795613986606; t_uid=ZhU8iMvoo4ojRmOtYi4bM9RVzo8JCPaJ; cna=JNONIwuL/lsCASpxEs1yYKwY; undefined_click_time=1795613987372; _gcl_au=1.1.253361895.1795613988; _ga=GA1.2.1282623157.1795613994; hng=VN|vi|VND|704; _uetvid=e67eb0a0edef11f1bd5c7733f0291337; _ga_3V5EYPLJ14=GS2.2.s1796173361$o7$g1$t1796178140$j60$l0$h0; lwrtk=AAIEaxBPR/Mlp8dH5mKt6FMEwt47tmFKws0RMywcwKfP9cfNjI4PTgQ=; _m_h5_tk=830df4c3a50bab230700942c69783b2b_1796214025820; _m_h5_tk_enc=d6ff3c6487170a06b1202dfe0b0d11e7; isg=BDEx-dHW_tC1AFLSZtLaMFtWQL3LHqWQhMStjRNGufhjOlGMX2_tYN4WWNZc8j3I; epssw=14*Zd0X-N_DDyD0VWz1F_pxphJ08uSX3WODDuSb8S9YSTZopzDDSDSxpl8Ii_Px_A2qw8dLYoq8oX4Rd7S5MsEvbzWbFjG331BElRKw5b_PYhNKTgWuvk11J1IBYIO-C7SJrX28202ODPDdtD68lU3czktXYl-OYjACXH4KGEG-Px25DDS5Ys9UW6PcHzRorKzqSzSswG8SehvhDV-Nh3psplAxP7v0C0g_S5-XAXpZDSU3oo82MaEoh3wzDF2GMZX8oZ76WFxpCf2w2qCHfIFciwQIoOAZSZl7bxqKP5bAG5Z6J6vMUWDDr46VtxiNMKcr6R3OPYCStxI4Wf2F6d0-Pf2PP5TlcJ38C5jz; x5sec=7b22617365727665722d6c617a6164613b33223a22307c434e367179646747454d2b6f6f2b4d424d49715a6d6666372f2f2f2f2f77453d222c22733b32223a2266656136363532313061323634343534227d; tfstk=gOmnRUZh12zQ8yATWcZBZRTGJx89AkZS4bI8wuFy75P_J9HrwuYrwjJQz8H-sfDSg7FUyp_yqjHbTXpQwPIonX0d9bgLa8PZ5BOBAHwrqjg6OBtBAfDrHfhuPpN8a7c-U2p9DnHIduZzqIKvDlWBSKhhz7zyURy0EdeFjusZcuZyMIQO4yt0VXwlR3GEQd28e_SraWzwI8yu4MzPYN5a15rzUwzFbAy0hwWF4bkwI8NaaurralJgFjHJ8Wirbc8QMpqMVJFijJ43gAx14g2dDyPqL5jyac2HNSkUsgS8M-Lz6ADptiMTA0l0HXKNxjDrh4ziq1R0NcDZY4k1tdrmIV3Y-VAFq5nLErrzSTSrIlV_k0r2012s7v3rAXXl4JiKDzVbSLS7yloYuqlhFKMaY8l7l0dfAWkrhmgYmHfbKVk0jgrG7ZrRDgwwec75Pyy_ISHYa-tLX2zZ6dvGuLaUCJNvIdb5Pyy_ISpMIZ8Q8RwQM; lzd_sid=13e4128ca06dbc09a7e2159a6b083ca4; _tb_token_=e9b5bffb3daa3',
}

for nid in nids:

    if os.path.exists(f"{full_folder}/{nid}.csv"):
        print(f"{datetime.now().replace(microsecond=0)}: Đã tồn tại sản phẩm {nid}")
        continue

    with open(f"{full_folder}/{nid}.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

    page = 1
    while page != 21:
        params = {
            'itemId': nid,
            'pageSize': '50',
            'filter': '0',
            'sort': '1',
            'pageNo': page,
        }

        response = requests.get('https://my.lazada.vn/pdp/review/getReviewList', params=params, cookies=cookies, headers=headers)
        response_json = response.json()

        # with open(f"{full_folder}/{nid}.json", "w", encoding="utf-8") as file:
        #     json.dump(response_json, file, indent=4, ensure_ascii=False)

        reviews = response_json.get("model", {}).get("items", {})
        if len(reviews) == 0:
            print(f"{datetime.now().replace(microsecond=0)}: Sản phẩm {nid} không có bình luận tại trang {page}!")
            break

        with open(f"{full_folder}/{nid}.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            # writer.writeheader()

            for review in reviews:
                writer.writerow({
                    "reviewRateId": review.get("reviewRateId"),
                    "boughtDate": review.get("boughtDate"),
                    "reviewContent": review.get("reviewContent"),
                    "reviewTime": review.get("reviewTime"),
                    "buyerId": review.get("buyerId"),
                    "buyerName": review.get("buyerName"),
                    "rating": review.get("rating"),
                    "likeCount": review.get("likeCount"),
                    "skuInfo": review.get("skuInfo")
                })
        print(f"{datetime.now().replace(microsecond=0)}: Đang cào bình luận sản phẩm {nid}, trang {page}, số lượng {len(reviews)}")
        page += 1

        time.sleep(random.randint(2, 5))
    
    time.sleep(random.randint(2, 5))

# print(len(reviews) == 0)