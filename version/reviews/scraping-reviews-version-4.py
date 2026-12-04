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
    'lzd_sid': '13e4128ca06dbc09a7e2159a6b083ca4',
    '_tb_token_': 'e9b5bffb3daa3',
    '_m_h5_tk': 'df9c58936ef87da2ed4521ea1ab296d3_1796373639637',
    '_m_h5_tk_enc': '54c641b6c672f703cdd2f81b0b9a580c',
    'lwrtk': 'AAIEaxLHDoJ7S1FV3O1A/EAnD02EOKED9ZhpHB9yZ8FTr5Kyocxwkp0=',
    'xlly_s': '1',
    'LZD_WEB_TRACER_ROOT_SPAN_ID': '94029f43d70616dc',
    'LZD_WEB_TRACER_TRACE_ID': '48b7945c5a84405eba3cceffc5d8d553',
    '_gid': 'GA1.2.630828752.1796363924',
    '_ga_3V5EYPLJ14': 'GS2.2.s1796363924$o8$g1$t1796364224$j56$l0$h0',
    'epssw': '14*ZMIx-QzDDynNAlcEDzKoao4jqUDZD0DPiEwS76T1SzCLhJtvfVMpGLYDoX8xpzz28LovsNT0XEOTmdBDDzDnnYSAoAR11jeZBJwWX5CUklgEnDSD_UeQAtpCo0jIbDv6LA_8hf7aTGWJK6SbgZpDSLDdWZGaO74kqMbNC60AciEax7vPqbj5YH25DDS5YWDGp5iFgG8ZedIDDLHdyDSPW7clDDSiKS0ff2t42VMJBgiVMH__ZnP0sS0DZdz-D_C2os8rMrbDbTZsOnjVJga_vWZP0CYLHc6OtMvDEbQ_cGpynd5pos0--okbCsWqIVOMDDDyQmpxMd_qtxt-PHxM0fSJYXa7a_yxMD_-i_HeP938ZO_Y',
    'isg': 'BHBwq0mx72FxWbNx_5Wro5KpQT7CuVQDvctMLmrBPkueJRDPEsuNk0cUfTVFsgzb',
    'x5sec': '7b22617365727665722d6c617a6164613b33223a22307c434d6e6a79646747454b3755346633342f2f2f2f2f77457769706d5a392f762f2f2f2f2f41513d3d222c22733b32223a2230303362626437613337383835353361227d',
    'tfstk': 'gqlo7pVlcYy50jKYHjNWxXPh2EJvN7NITDCLvWEe3orbea3EvWvEvc87Ly3Kmm0IbkEzpU6etc3_40L7v-CnS0DR2DM8Yyrqh3tWNQaEtcMXV3OWNm0EWmn3dUZLYkmK8YLv6C3SPWNUthd961M1VKmu8yre8rzTWEUPiW1q1WNeXhBAT8OgO0a3ymMEuE4LJM5EYuy2oyz3T_yFatS4coPU8krF0IzT8T5rYW8muoaUTkoUUE0qimvzVXlqgLMu4SszN8l0r8qZoI1FtsaPXl0zD65Uqz2uH4rcT6ljpRKmJuJ1kkN8Vq4oAC17aJDEwSly0BPZCmc3Q5vpP8unnDN-geWzbYn8gbkG86u0Zo2KwRjkmllSufN4HC8iuji-Pj0d8BzxXouSaWAw57Vz4S4j9n1zxxkEw8NC4HqIiqlrKg7R3OPd66a2JjWCd8zbol3TYPO8MYyqDEYcQewzlzZ9oEXCdG1F9t8DoOJUUraY4',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://my.lazada.vn//pdp/review/getReviewList/_____tmd_____/punish?x5secdata=xfYq4FxzBQkMM8Q2SisLMHZqRA-ZHtR-rHldIuttASyS7cUzzx0Ps7TpXxk861mY35b9_8rKDM5aSpY3mSiHvlEL0D6UFM2P79QXM6o94OHlfWPU-hNelxF6GZqMPcpSCkD5J8lvzLrz4RGHnlKK1tUT1eNH_FjbTnOa-3Ni6p6OMp2eZqf8C3Hyb8uZm86NHxrrDIQnSu5nPLIDtD-Vsy421Ex3dkE-JcNe2dIBy2SRkbzpV76BxRVbfOIf60KpoUPUoOk5fTIktsyzO6uuwYVnlTAFdKn4dUtgrJEkdKIxFyD6D_RRVQA1DFvoiSKHo_As0yksqLV5ee8n_YvMiokH02hLcaCqlQEVceAsBmO1QzefGM0jYmWH4owpIPLRR4c0_13r08DS9WC0I3yMpOwHqUKXqbbQ7iv4dhyqpbD-91pd0WqTjP2RLntDzIhGk1KvCJtN0BFE9Wv5Xr5SH3D0tYl5RKuYXuyR3CHnkA5vKsUDS2QzTBV2-mBeYKkoA4AlKXr7PzhPxLk4Tf5NHlHg7dB5olWLWqAUwipe9zxkftMph-9FP7fb4aVxagltMy__bx__my.lazada.vn%2fpdp%2freview%2fgetReviewList&x5step=1',
    'sec-ch-ua': '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36',
    # 'cookie': 'client_type=desktop; lwrid=AgGiEu7obgfIVEjcmdaOX39uI7gs; lzd_cid=97d15dfd-070a-42f3-8feb-51f55d167163; t_fv=1795613986606; t_uid=ZhU8iMvoo4ojRmOtYi4bM9RVzo8JCPaJ; cna=JNONIwuL/lsCASpxEs1yYKwY; undefined_click_time=1795613987372; _gcl_au=1.1.253361895.1795613988; _ga=GA1.2.1282623157.1795613994; hng=VN|vi|VND|704; _uetvid=e67eb0a0edef11f1bd5c7733f0291337; lzd_sid=13e4128ca06dbc09a7e2159a6b083ca4; _tb_token_=e9b5bffb3daa3; _m_h5_tk=df9c58936ef87da2ed4521ea1ab296d3_1796373639637; _m_h5_tk_enc=54c641b6c672f703cdd2f81b0b9a580c; lwrtk=AAIEaxLHDoJ7S1FV3O1A/EAnD02EOKED9ZhpHB9yZ8FTr5Kyocxwkp0=; xlly_s=1; LZD_WEB_TRACER_ROOT_SPAN_ID=94029f43d70616dc; LZD_WEB_TRACER_TRACE_ID=48b7945c5a84405eba3cceffc5d8d553; _gid=GA1.2.630828752.1796363924; _ga_3V5EYPLJ14=GS2.2.s1796363924$o8$g1$t1796364224$j56$l0$h0; epssw=14*ZMIx-QzDDynNAlcEDzKoao4jqUDZD0DPiEwS76T1SzCLhJtvfVMpGLYDoX8xpzz28LovsNT0XEOTmdBDDzDnnYSAoAR11jeZBJwWX5CUklgEnDSD_UeQAtpCo0jIbDv6LA_8hf7aTGWJK6SbgZpDSLDdWZGaO74kqMbNC60AciEax7vPqbj5YH25DDS5YWDGp5iFgG8ZedIDDLHdyDSPW7clDDSiKS0ff2t42VMJBgiVMH__ZnP0sS0DZdz-D_C2os8rMrbDbTZsOnjVJga_vWZP0CYLHc6OtMvDEbQ_cGpynd5pos0--okbCsWqIVOMDDDyQmpxMd_qtxt-PHxM0fSJYXa7a_yxMD_-i_HeP938ZO_Y; isg=BHBwq0mx72FxWbNx_5Wro5KpQT7CuVQDvctMLmrBPkueJRDPEsuNk0cUfTVFsgzb; x5sec=7b22617365727665722d6c617a6164613b33223a22307c434d6e6a79646747454b3755346633342f2f2f2f2f77457769706d5a392f762f2f2f2f2f41513d3d222c22733b32223a2230303362626437613337383835353361227d; tfstk=gqlo7pVlcYy50jKYHjNWxXPh2EJvN7NITDCLvWEe3orbea3EvWvEvc87Ly3Kmm0IbkEzpU6etc3_40L7v-CnS0DR2DM8Yyrqh3tWNQaEtcMXV3OWNm0EWmn3dUZLYkmK8YLv6C3SPWNUthd961M1VKmu8yre8rzTWEUPiW1q1WNeXhBAT8OgO0a3ymMEuE4LJM5EYuy2oyz3T_yFatS4coPU8krF0IzT8T5rYW8muoaUTkoUUE0qimvzVXlqgLMu4SszN8l0r8qZoI1FtsaPXl0zD65Uqz2uH4rcT6ljpRKmJuJ1kkN8Vq4oAC17aJDEwSly0BPZCmc3Q5vpP8unnDN-geWzbYn8gbkG86u0Zo2KwRjkmllSufN4HC8iuji-Pj0d8BzxXouSaWAw57Vz4S4j9n1zxxkEw8NC4HqIiqlrKg7R3OPd66a2JjWCd8zbol3TYPO8MYyqDEYcQewzlzZ9oEXCdG1F9t8DoOJUUraY4',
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