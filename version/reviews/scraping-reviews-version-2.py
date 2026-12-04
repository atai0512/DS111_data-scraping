import json
import os
import argparse
import  pandas as pd
import csv

parser = argparse.ArgumentParser()
parser.add_argument("--file", type=str, required=True, help="File Path")
args = parser.parse_args()

data = pd.read_csv(args.file)
# print(data.head()[["name", "nid"]])

nids = data["nid"].to_list()
# print(nids)

nid = nids[0]
# print(nid)

folder = args.file.split("\\")[-1].split(".")[0]
# print(folder)

full_folder = f"data/reviews/{folder}"

try:
    os.mkdir(full_folder)
except:
    print(f"{full_folder} already exists!")

import requests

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
    'xlly_s': '1',
    '_gid': 'GA1.2.1609463814.1796135419',
    'lzd_sid': '1d4e0f598e28a83e138c7691930d688d',
    '_tb_token_': '5f3e93e5ee335',
    'LZD_WEB_TRACER_ROOT_SPAN_ID': 'cdf8304187bf922a',
    'LZD_WEB_TRACER_TRACE_ID': '427668f157ea4348b1e8a2642ce7e61b',
    '_uetsid': 'e67e4f20edef11f194a45377567c55eb',
    '_uetvid': 'e67eb0a0edef11f1bd5c7733f0291337',
    '_ga_3V5EYPLJ14': 'GS2.2.s1796173361$o7$g1$t1796178140$j60$l0$h0',
    '_m_h5_tk': '0ee07fcdf0c90bc44a86b109d534e64c_1796191368792',
    '_m_h5_tk_enc': 'c2d577549972c3be5223d1e9e6376ed3',
    'lwrtk': 'AAIEaxBPR/Mlp8dH5mKt6FMEwt47tmFKws0RMywcwKfP9cfNjI4PTgQ=',
    'x5sec': '7b22617365727665722d6c617a6164613b33223a22307c434b506276396747454937346d6577444d49715a6d6666372f2f2f2f2f77453d222c22733b32223a2261623034373163656361623164616530227d',
    'isg': 'BOHh9cwMLr8AxoLCVkIKAGvm8K37jlWAtFQdvUO3-Om7qgV8g91JUTimCMYsW-24',
    'epssw': '14*loUx-SYDDyBmBa8SVDKoakpP4YDZja7oDDK1EBOKoOdmODDnoX1DW6-ZWZYdvW0Do70DPH2ZWHdpdk2TAyuCpDYDSSD4OzDOYGRFSP7k_hRj4hbiL9A3kaWvryLObhc3t3McZWt031t2J9G8tLxRDgzDzDYtG_PugTVeQRiyyk85_obDzwcf0r9vDDS5YWDDDWSDhoUJDDl2rgjOediwEGbZadhgQdrNs0PDDG8BBOM3fnDwGgUQl9eAgWDeAG8ZMOL1ooook3O0IDulhOpiRvcBcDwLnMec8jAQVyDTR67_cPIfnGpmp0uTd7OG-7QXDkODDP5ArlALBRCEcJJeb_CJcLYYPzHfPLiH33Od-XcriTe8sRNYPWu-n0TB',
    'tfstk': 'foWKe6wVLP43SryKg_NMMhg26GqGN9IF5wSjEUYnNNQOciuHNaVUNLQVyQGlqpsWNN_jt9Yk-NI5ugOCxQOI1ctvcbtSdv69P3KqdYtWPh962HO5rUj32DWOkYD38WSSeLv7rTe0nMS9QLa0oU0hZavXAHtSre96C7z_2d20nMSIfak8c-bh8MI2iU9WOUt6fF-2Pv_WNCM673-SR3MQXGT7N4r43EW5CONeWY_xhin8P3RplGwZdvn9YqY5AFHSFKey6Ew6WYM5WHSkr5piH7YfgeADVNwipLI62Ndc9rHdygsVNCB-Rkbf5_QWb1z-wEC5xs5W6kwCXpLpNOAZAbpdNwWJT6nz0G9C7s82O5zwX9XDwERt5ysGXeOAwgPAntnttqYvqXZTXblyOhocV6IWTdhJHhL0jfcraCxwXEqTXblyOh-9ol2mabRMb',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36',
    # 'cookie': 'client_type=desktop; lwrid=AgGiEu7obgfIVEjcmdaOX39uI7gs; lzd_cid=97d15dfd-070a-42f3-8feb-51f55d167163; t_fv=1795613986606; t_uid=ZhU8iMvoo4ojRmOtYi4bM9RVzo8JCPaJ; cna=JNONIwuL/lsCASpxEs1yYKwY; undefined_click_time=1795613987372; _gcl_au=1.1.253361895.1795613988; _ga=GA1.2.1282623157.1795613994; hng=VN|vi|VND|704; xlly_s=1; _gid=GA1.2.1609463814.1796135419; lzd_sid=1d4e0f598e28a83e138c7691930d688d; _tb_token_=5f3e93e5ee335; LZD_WEB_TRACER_ROOT_SPAN_ID=cdf8304187bf922a; LZD_WEB_TRACER_TRACE_ID=427668f157ea4348b1e8a2642ce7e61b; _uetsid=e67e4f20edef11f194a45377567c55eb; _uetvid=e67eb0a0edef11f1bd5c7733f0291337; _ga_3V5EYPLJ14=GS2.2.s1796173361$o7$g1$t1796178140$j60$l0$h0; _m_h5_tk=0ee07fcdf0c90bc44a86b109d534e64c_1796191368792; _m_h5_tk_enc=c2d577549972c3be5223d1e9e6376ed3; lwrtk=AAIEaxBPR/Mlp8dH5mKt6FMEwt47tmFKws0RMywcwKfP9cfNjI4PTgQ=; x5sec=7b22617365727665722d6c617a6164613b33223a22307c434b506276396747454937346d6577444d49715a6d6666372f2f2f2f2f77453d222c22733b32223a2261623034373163656361623164616530227d; isg=BOHh9cwMLr8AxoLCVkIKAGvm8K37jlWAtFQdvUO3-Om7qgV8g91JUTimCMYsW-24; epssw=14*loUx-SYDDyBmBa8SVDKoakpP4YDZja7oDDK1EBOKoOdmODDnoX1DW6-ZWZYdvW0Do70DPH2ZWHdpdk2TAyuCpDYDSSD4OzDOYGRFSP7k_hRj4hbiL9A3kaWvryLObhc3t3McZWt031t2J9G8tLxRDgzDzDYtG_PugTVeQRiyyk85_obDzwcf0r9vDDS5YWDDDWSDhoUJDDl2rgjOediwEGbZadhgQdrNs0PDDG8BBOM3fnDwGgUQl9eAgWDeAG8ZMOL1ooook3O0IDulhOpiRvcBcDwLnMec8jAQVyDTR67_cPIfnGpmp0uTd7OG-7QXDkODDP5ArlALBRCEcJJeb_CJcLYYPzHfPLiH33Od-XcriTe8sRNYPWu-n0TB; tfstk=foWKe6wVLP43SryKg_NMMhg26GqGN9IF5wSjEUYnNNQOciuHNaVUNLQVyQGlqpsWNN_jt9Yk-NI5ugOCxQOI1ctvcbtSdv69P3KqdYtWPh962HO5rUj32DWOkYD38WSSeLv7rTe0nMS9QLa0oU0hZavXAHtSre96C7z_2d20nMSIfak8c-bh8MI2iU9WOUt6fF-2Pv_WNCM673-SR3MQXGT7N4r43EW5CONeWY_xhin8P3RplGwZdvn9YqY5AFHSFKey6Ew6WYM5WHSkr5piH7YfgeADVNwipLI62Ndc9rHdygsVNCB-Rkbf5_QWb1z-wEC5xs5W6kwCXpLpNOAZAbpdNwWJT6nz0G9C7s82O5zwX9XDwERt5ysGXeOAwgPAntnttqYvqXZTXblyOhocV6IWTdhJHhL0jfcraCxwXEqTXblyOh-9ol2mabRMb',
}

params = {
    'itemId': nid,
    'pageSize': '50',
    'filter': '0',
    'sort': '1',
    'pageNo': '1',
}

response = requests.get('https://my.lazada.vn/pdp/review/getReviewList', params=params, cookies=cookies, headers=headers)

print(response.url)

response_json = response.json()

with open(f"{full_folder}/{nid}.json", "w", encoding="utf-8") as file:
    json.dump(response_json, file, indent=4, ensure_ascii=False)

reviews = response_json.get("model", {}).get("items", {})

# review = reviews[0]
# print(review)
# print(type(review))

fields = ["reviewRateId", "boughtDate", "reviewContent", "reviewTime", "buyerId", "buyerName", "rating", "likeCount", "skuInfo"]

print(full_folder)

with open(f"{full_folder}/{nid}.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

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
