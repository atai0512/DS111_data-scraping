import os
import csv
import time
import random
import requests
import pandas as pd
from datetime import datetime
from pathlib import Path
from websites import cookies, headers

fields = ["reviewRateId", "boughtDate", "reviewContent", "reviewTime", "buyerId", "buyerName", "rating", "likeCount", "skuInfo"]

products_folder = Path("data/products").resolve()

for file in products_folder.iterdir():
    folder = str(file).split("\\")[-1].split(".")[0]
    full_folder = f"data/reviews/{folder}"

    try:
        os.mkdir(full_folder)
        print(f"{datetime.now().replace(microsecond=0)}: Đã tạo folder {full_folder}")
    except:
        print(f"{datetime.now().replace(microsecond=0)}: Folder {full_folder} đã tồn tại")

    data = pd.read_csv(str(file))
    nids = data["nid"].to_list()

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

            reviews = response_json.get("model", {}).get("items", {})
            if len(reviews) == 0:
                print(f"{datetime.now().replace(microsecond=0)}: Sản phẩm {nid} không có bình luận tại trang {page}!")
                break

            with open(f"{full_folder}/{nid}.csv", "a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fields)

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
