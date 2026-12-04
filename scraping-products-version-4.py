import requests
# import json
import csv
import os
import time
import random
import argparse

cookies = {
    '__wpkreporterwid_': 'a35f70af-0c36-453e-8238-10f985da6e1f',
    'lwrid': 'AgGiEu7obgfIVEjcmdaOX39uI7gs',
    'lzd_cid': '97d15dfd-070a-42f3-8feb-51f55d167163',
    't_fv': '1795613986606',
    't_uid': 'ZhU8iMvoo4ojRmOtYi4bM9RVzo8JCPaJ',
    'cna': 'JNONIwuL/lsCASpxEs1yYKwY',
    'undefined_click_time': '1795613987372',
    '_gcl_au': '1.1.253361895.1795613988',
    '_bl_uid': 'eCmR3wOXwIv66n7nmg69bF64C98h',
    'xlly_s': '1',
    '_ga': 'GA1.2.1282623157.1795613994',
    '_gid': 'GA1.2.173169104.1795613994',
    '__itrace_wid': '89b370fa-7848-4148-2d1b-a7ace35ba27e',
    'EGG_SESS': 'S_Gs1wHo9OvRHCMp98md7Aqvo2TGp-mM1ookmzhBNY1aT8jP-jn5z_s-dSn53AjIdMXSkzCpKlio3LxG_6xmsLSrhO0e4y_ChZl8fjtxtPgmSW3eOrPeDsMwdCmu7WbTzbczB0zpckyAFju36umXBpvzPjSPQJ_eyqSTXYS_MTY=',
    't_sid': 'v2PNOncl8XX79o2qt2PMWrdWkspuexTg',
    'utm_origin': 'https://www.google.com/',
    'utm_channel': 'SEO',
    'lzd_sid': '1f80b66a6d00991e7e3dd5ef5b78fa47',
    '_tb_token_': 'e385e367e3987',
    '_m_h5_tk': '4ce2a6a5965a8a7c30eea7990793b7d0_1795666693113',
    '_m_h5_tk_enc': '2306c3f348ea68c2ec1d86d639a961e8',
    'lwrtk': 'AAIEawgDLZngI0wEXH0bLnaH0qtE0GMOBvjPqnUrWDOCad5ZlCieqi8=',
    'dsa_category_disclaimer': 'true',
    'LZD_WEB_TRACER_ROOT_SPAN_ID': '183d294b44b83b05',
    'LZD_WEB_TRACER_TRACE_ID': 'a7734c544daa4ccab9e57b1ab5361933',
    '_ga_3V5EYPLJ14': 'GS2.2.s1795658446$o2$g1$t1795658512$j59$l0$h0',
    'tfstk': 'fHkeyE_-HppEJT8CGyyy06r2vcwLB-LjEYa7q0muAy4hd9_o_V3PVHLJ9f5o7PUWvkg7Uz4sy4aIOeBr7JHsOTaBJ8ool88XlK9jvcyTEETXCqJR48qkFzqfqRqge8YX5cMjwOy-J2WVxuoMbuZRZ_0lE52gWu7uq443sNq4D84kuKURDOKasEm0S4iA9fDFRUqOETDH9Wzq5_6lEArUTYxLSTmnQkPUnDMfhz3_jAMaG5sWARmx12qa3p7YYfm4KukJm_zzavea7qJcelhn8AVrC3dKbYzUivVNmTiTUu0uafLVhkyI_SkE93QixqaEiJn50eiagfPYj5jPtgR1yl4A6YhFr_P3XlzXbhzMYGVX3dmmC_C89fEalHKdw_F3XlzXbh5RwWeYbrtpv',
    'hng': 'VN|vi|VND|704',
    'userLanguageML': 'vi',
    'epssw': '14*tF3bx03DDW1nVDz11LEoaoCEF0GDSDDPoun5FAqAyzdoa0DDoX4ZDDPPQAgWJUFpUJ61azzDnqjADDT11TOnWccCyi1Rc9k19O0vevLknw5QWUZ4q458NyhIuVpsg5OOR49LNfjDS95SY4G-MqGsAxnqMs0AciEeDbsTK3b5YWDDDDS5YWDZbNi3BzDDeSpwOHvTy2IDWKD9edeZuVH3dHuZcSZzZ7CMpZDQB_3cRWfDG9z-DsE1ooU-DfrSf0crlaX4kSPSTwzZAxILHc6OtMUz-NHv38InzjvgP0PF8n3FrO4qI6eCDDD5Qmz86Yu-PWu-P5FXPOu8Bl-d_uO86zu2i_W4Hd38t0ANGz..',
    'isg': 'BMPDMt7qrC0Va2BYAPRIylVYUodtOFd6Wpp_h_WgFyKZtOPWfQzPyqonLlz6FK9y',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en',
    'priority': 'u=1, i',
    'referer': 'https://www.lazada.vn/',
    'sec-ch-ua': '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36',
    'x-csrf-token': 'e385e367e3987',
    # 'cookie': '__wpkreporterwid_=a35f70af-0c36-453e-8238-10f985da6e1f; lwrid=AgGiEu7obgfIVEjcmdaOX39uI7gs; lzd_cid=97d15dfd-070a-42f3-8feb-51f55d167163; t_fv=1795613986606; t_uid=ZhU8iMvoo4ojRmOtYi4bM9RVzo8JCPaJ; cna=JNONIwuL/lsCASpxEs1yYKwY; undefined_click_time=1795613987372; _gcl_au=1.1.253361895.1795613988; _bl_uid=eCmR3wOXwIv66n7nmg69bF64C98h; xlly_s=1; _ga=GA1.2.1282623157.1795613994; _gid=GA1.2.173169104.1795613994; __itrace_wid=89b370fa-7848-4148-2d1b-a7ace35ba27e; EGG_SESS=S_Gs1wHo9OvRHCMp98md7Aqvo2TGp-mM1ookmzhBNY1aT8jP-jn5z_s-dSn53AjIdMXSkzCpKlio3LxG_6xmsLSrhO0e4y_ChZl8fjtxtPgmSW3eOrPeDsMwdCmu7WbTzbczB0zpckyAFju36umXBpvzPjSPQJ_eyqSTXYS_MTY=; t_sid=v2PNOncl8XX79o2qt2PMWrdWkspuexTg; utm_origin=https://www.google.com/; utm_channel=SEO; lzd_sid=1f80b66a6d00991e7e3dd5ef5b78fa47; _tb_token_=e385e367e3987; _m_h5_tk=4ce2a6a5965a8a7c30eea7990793b7d0_1795666693113; _m_h5_tk_enc=2306c3f348ea68c2ec1d86d639a961e8; lwrtk=AAIEawgDLZngI0wEXH0bLnaH0qtE0GMOBvjPqnUrWDOCad5ZlCieqi8=; dsa_category_disclaimer=true; LZD_WEB_TRACER_ROOT_SPAN_ID=183d294b44b83b05; LZD_WEB_TRACER_TRACE_ID=a7734c544daa4ccab9e57b1ab5361933; _ga_3V5EYPLJ14=GS2.2.s1795658446$o2$g1$t1795658512$j59$l0$h0; tfstk=fHkeyE_-HppEJT8CGyyy06r2vcwLB-LjEYa7q0muAy4hd9_o_V3PVHLJ9f5o7PUWvkg7Uz4sy4aIOeBr7JHsOTaBJ8ool88XlK9jvcyTEETXCqJR48qkFzqfqRqge8YX5cMjwOy-J2WVxuoMbuZRZ_0lE52gWu7uq443sNq4D84kuKURDOKasEm0S4iA9fDFRUqOETDH9Wzq5_6lEArUTYxLSTmnQkPUnDMfhz3_jAMaG5sWARmx12qa3p7YYfm4KukJm_zzavea7qJcelhn8AVrC3dKbYzUivVNmTiTUu0uafLVhkyI_SkE93QixqaEiJn50eiagfPYj5jPtgR1yl4A6YhFr_P3XlzXbhzMYGVX3dmmC_C89fEalHKdw_F3XlzXbh5RwWeYbrtpv; hng=VN|vi|VND|704; userLanguageML=vi; epssw=14*tF3bx03DDW1nVDz11LEoaoCEF0GDSDDPoun5FAqAyzdoa0DDoX4ZDDPPQAgWJUFpUJ61azzDnqjADDT11TOnWccCyi1Rc9k19O0vevLknw5QWUZ4q458NyhIuVpsg5OOR49LNfjDS95SY4G-MqGsAxnqMs0AciEeDbsTK3b5YWDDDDS5YWDZbNi3BzDDeSpwOHvTy2IDWKD9edeZuVH3dHuZcSZzZ7CMpZDQB_3cRWfDG9z-DsE1ooU-DfrSf0crlaX4kSPSTwzZAxILHc6OtMUz-NHv38InzjvgP0PF8n3FrO4qI6eCDDD5Qmz86Yu-PWu-P5FXPOu8Bl-d_uO86zu2i_W4Hd38t0ANGz..; isg=BMPDMt7qrC0Va2BYAPRIylVYUodtOFd6Wpp_h_WgFyKZtOPWfQzPyqonLlz6FK9y',
}

# with open("response.json", "w", encoding="utf-8") as f:
#     json.dump(data, f, indent=4, ensure_ascii=False)

file_exits = os.path.exists("products.csv")
fields = ["name", "nid", "sellerName", "sellerId", "brandName", "brandId", "price", "itemSoldCntShow", "ratingScore", "review", "location", "inStock", "itemUrl"]

parser = argparse.ArgumentParser()
parser.add_argument("--brand", type=str, required=True, help="Brand Name")
parser.add_argument("--pages", type=int, default=1, help="Number of Pages")
parser.add_argument("--folder", type=str, default="data", help="Folder name")
args = parser.parse_args()

try:
    os.mkdir(args.folder)
except:
    print("folder for data already exists!")

# Write file
with open(f"{args.folder}/{args.brand}_products.csv", "a", encoding="utf-8-sig", newline="") as f:
    for page in range(1, args.pages + 1):
        # Scrape data
        params = {
            'ajax': 'true',
            'from': 'wangpu',
            'isFirstRequest': 'true',
            'langFlag': 'en',
            'page': page,
            'pageTypeId': '2',
            'q': 'All-Products',
        }
        response = requests.get(f'https://www.lazada.vn/{args.brand}/', params=params, cookies=cookies, headers=headers)
        data = response.json()
        items = data.get("mods", {}).get("listItems", [])

        # Write data
        writer = csv.DictWriter(f, fieldnames=fields)
        if not file_exits:
            writer.writeheader()
            file_exits = True

        for item in items:
            writer.writerow({
                "name": item.get("name"),
                "nid": item.get("nid"),
                "sellerName": item.get("sellerName"),
                "sellerId": item.get("sellerId"),
                "brandName": item.get("brandName"),
                "brandId": item.get("brandId"),
                "price": item.get("price"),
                "itemSoldCntShow": item.get("itemSoldCntShow") if item.get("itemSoldCntShow") else "0 đã bán",
                "ratingScore": item.get("ratingScore") if item.get("ratingScore") else "0.0",
                "review": item.get("review") if item.get("review") else "0",
                "location": item.get("location"),
                "inStock": item.get("inStock"),
                "itemUrl": "https:" + item.get("itemUrl")
            })
            
        time.sleep(random.randint(2, 5))
