import json
import os
import argparse
import  pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument("--file", type=str, required=True, help="File Path")
args = parser.parse_args()

data = pd.read_csv(args.file)
print(data.head()[["name", "nid"]])

nids = data["nid"].to_list()
print(nids)

nid = nids[0]
print(nid)

folder = args.file.split("\\")[-1].split(".")[0]
print(folder)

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
    'lwrtk': 'AAIEaw/eqJZ5QswAGzNXctIWDPihsz8+BapmxEqRkfBUC+NInRkgvcA=',
    '_m_h5_tk': '4f909f93938377195e8823d6484b46cc_1796180555490',
    '_m_h5_tk_enc': 'a2e58bee8b4e3cf103f00a34e0dbdda7',
    'LZD_WEB_TRACER_ROOT_SPAN_ID': 'cdf8304187bf922a',
    'LZD_WEB_TRACER_TRACE_ID': '427668f157ea4348b1e8a2642ce7e61b',
    '_uetsid': 'e67e4f20edef11f194a45377567c55eb',
    '_uetvid': 'e67eb0a0edef11f1bd5c7733f0291337',
    '_ga_3V5EYPLJ14': 'GS2.2.s1796173361$o7$g1$t1796178140$j60$l0$h0',
    't_sid': 'y4OHK19ATocGNg9E7ZCMzG0OYQPZzE5p',
    'utm_channel': 'NA',
    'x5sec': '7b22617365727665722d6c617a6164613b33223a22307c434a2f3376646747454e6979352b67474d49715a6d6666372f2f2f2f2f77453d222c22733b32223a2264316338396334336136373736663933227d',
    'epssw': '14*Wh_f0zODDWTwVzDaeOznDKhPh_zZdDznWZ32aCuPGLJoa0DDoX4DDr_DDtdpEPt82M5jaWnDoQlgRw2-Dz-7yEtkjgvzI0dGHFfz0mTHaAdpEu8Skj_Q_f9r6SlP1S2L9SSSWgzDUmUUWw6SdFb83-LoGdK4dtJiXuet0emwDDS5YWDDDDDDSFuyY3fZDDdUeRtPWICngZzzzuDDDrwWmpZwgxzBVVBXBPAsDSz3PW2mpOyrPW-XpPr9MZ7-M776j_q_SYdODAQHfrpinPfjm5YPC2bxYnCVP5svTMZ6BRDPjzDDrfh_6R7NMKcrtxt9HIVSPuu48uZHtxt80Tx8-jU-PLI96Du.',
    'isg': 'BKGhjCwobn8mZMKClgJKwKumsG27ThVA9JRdfQN2kajvasE8S5wRESroyIZsgq14',
    'tfstk': 'fHeqLfYTptB2Nz_XOqkNYdqHOUMxEvQCsRgsjlqicq0DhKTgazUwfiQOM7Rgz43sfx_9IVrLXq01WAwPQDipiCmmj4qoY4JjjK0mqQmKxmmMIlxZjzau7fIx5V0a5lVfV96QDoHtSA7Cd9tCSxhU3VYsIfYAhu7CR967mVlpCwMj378XGc3omd0isgooADDimIcc44mZvCY0SAY2r0_Mw6cR-k0u5WT9B8_Dv4pMI-fxg2rH1dvgUml4StgkImwr0jk3cJ9IWziuF8lINhsjEkF7o0kF3en4ZkkmbRIH_VlaHYuz89vt2S44Efy5XsEzQql3nb-HCuHZjPcawwJI0xNrT-PAXUq0RqPnHltFlulUaXnoZhRc4xTtq2d8BS8M_jm-42sP44j2qX6FEk2W6ChYw0uCDid96jm-42sP4CdtMvnrRiIA.',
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
    # 'cookie': 'client_type=desktop; lwrid=AgGiEu7obgfIVEjcmdaOX39uI7gs; lzd_cid=97d15dfd-070a-42f3-8feb-51f55d167163; t_fv=1795613986606; t_uid=ZhU8iMvoo4ojRmOtYi4bM9RVzo8JCPaJ; cna=JNONIwuL/lsCASpxEs1yYKwY; undefined_click_time=1795613987372; _gcl_au=1.1.253361895.1795613988; _ga=GA1.2.1282623157.1795613994; hng=VN|vi|VND|704; xlly_s=1; _gid=GA1.2.1609463814.1796135419; lzd_sid=1d4e0f598e28a83e138c7691930d688d; _tb_token_=5f3e93e5ee335; lwrtk=AAIEaw/eqJZ5QswAGzNXctIWDPihsz8+BapmxEqRkfBUC+NInRkgvcA=; _m_h5_tk=4f909f93938377195e8823d6484b46cc_1796180555490; _m_h5_tk_enc=a2e58bee8b4e3cf103f00a34e0dbdda7; LZD_WEB_TRACER_ROOT_SPAN_ID=cdf8304187bf922a; LZD_WEB_TRACER_TRACE_ID=427668f157ea4348b1e8a2642ce7e61b; _uetsid=e67e4f20edef11f194a45377567c55eb; _uetvid=e67eb0a0edef11f1bd5c7733f0291337; _ga_3V5EYPLJ14=GS2.2.s1796173361$o7$g1$t1796178140$j60$l0$h0; t_sid=y4OHK19ATocGNg9E7ZCMzG0OYQPZzE5p; utm_channel=NA; x5sec=7b22617365727665722d6c617a6164613b33223a22307c434a2f3376646747454e6979352b67474d49715a6d6666372f2f2f2f2f77453d222c22733b32223a2264316338396334336136373736663933227d; epssw=14*Wh_f0zODDWTwVzDaeOznDKhPh_zZdDznWZ32aCuPGLJoa0DDoX4DDr_DDtdpEPt82M5jaWnDoQlgRw2-Dz-7yEtkjgvzI0dGHFfz0mTHaAdpEu8Skj_Q_f9r6SlP1S2L9SSSWgzDUmUUWw6SdFb83-LoGdK4dtJiXuet0emwDDS5YWDDDDDDSFuyY3fZDDdUeRtPWICngZzzzuDDDrwWmpZwgxzBVVBXBPAsDSz3PW2mpOyrPW-XpPr9MZ7-M776j_q_SYdODAQHfrpinPfjm5YPC2bxYnCVP5svTMZ6BRDPjzDDrfh_6R7NMKcrtxt9HIVSPuu48uZHtxt80Tx8-jU-PLI96Du.; isg=BKGhjCwobn8mZMKClgJKwKumsG27ThVA9JRdfQN2kajvasE8S5wRESroyIZsgq14; tfstk=fHeqLfYTptB2Nz_XOqkNYdqHOUMxEvQCsRgsjlqicq0DhKTgazUwfiQOM7Rgz43sfx_9IVrLXq01WAwPQDipiCmmj4qoY4JjjK0mqQmKxmmMIlxZjzau7fIx5V0a5lVfV96QDoHtSA7Cd9tCSxhU3VYsIfYAhu7CR967mVlpCwMj378XGc3omd0isgooADDimIcc44mZvCY0SAY2r0_Mw6cR-k0u5WT9B8_Dv4pMI-fxg2rH1dvgUml4StgkImwr0jk3cJ9IWziuF8lINhsjEkF7o0kF3en4ZkkmbRIH_VlaHYuz89vt2S44Efy5XsEzQql3nb-HCuHZjPcawwJI0xNrT-PAXUq0RqPnHltFlulUaXnoZhRc4xTtq2d8BS8M_jm-42sP44j2qX6FEk2W6ChYw0uCDid96jm-42sP4CdtMvnrRiIA.',
}

params = {
    'itemId': nid,
    'pageSize': '50',
    'filter': '0',
    'sort': '1',
    'pageNo': '1',
}

response = requests.get('https://my.lazada.vn/pdp/review/getReviewList', params=params, cookies=cookies, headers=headers)

response_json = response.json()

with open(f"{full_folder}/{nid}.json", "w", encoding="utf-8") as file:
    json.dump(response_json, file, indent=4, ensure_ascii=False)
