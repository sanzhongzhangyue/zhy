import os
import re
import time
import requests
from DrissionPage import ChromiumPage

os.makedirs("video1", exist_ok=True)
headers={"cookie":"enter_pc_once=1; UIFID_TEMP=ed3eadd74fe8fd7fe8cc39b2f8425a87324d41d3f6a0cfdc014da4c26c654051f95735d07bf95b8d1e73acfd66f27a5da1e76f6ef2ee1ed4cc8eafc494a79124e0c7bc816631f0f33a98b46669b87582; gfkadpd=6383,6241; s_v_web_id=verify_mxmwxiw0_yLYmu1dZ_GHtV_4KmI_84kK_dD6WAzifUg2M; hevc_supported=true; dy_swidth=1920; dy_sheight=1080; fpk1=U2FsdGVkX19np+fMO0mR74fKUycc9Oe4M5kQxVBjZejXWH5zAwlsSpyVnphrll0Bo3pvEWrjm5XHg4h9OTTcWw==; fpk2=91e1a2a41c0741f7f47615ab9de2fb8a; passport_csrf_token=1e8a0540e2e4cbbd467b50ceb0d9b98a; passport_csrf_token_default=1e8a0540e2e4cbbd467b50ceb0d9b98a; bd_ticket_guard_regenerate_keys_time=2026-12-14/14:50:04; bd_ticket_guide_tool=0; download_guide=%221%2F20261214%2F0%22; passport_mfa_token=CjcP7VDIhb0l%2BwgP2mwwEJRFN4Xru4U75CZCPl7Anjtbyw%2Fw9tTvnLYSC2LHyNTbSSthtoFkehEQGkoKPAAAAAAAAAAAAABRQSXYs8W3sXw70QAY25OsG39VLBFml9bE%2FxLfKz9Lw85gZQSHZmx%2B7BpxbbNsjFcZqxDqnaQOGPax0WwgAiIBA4QtL4o%3D; d_ticket=a042337f3682be24f169e5db5448f56689fb2; passport_assist_user=CkFv82Gc5wEEBnkfrj2chA3X_1JkXhGntWdSrzdNTJD9H59PU90dD6LJNsDofbUvheEtaQfq8_02AnoYfP1uj_fjQRpKCjwAAAAAAAAAAAAAUUHWeyVN_wNxatbjP3fNymPRxhkBGpcjKOoFmLlsQ5hQfsMEeWpWNQpkXiW2MQ7VIkgQ6p2kDhiJr9ZUIAEiAQNjivNL; n_mh=B8P5JzpU-_n21iNSJgzC-t4SMfWpbCx7yZIOORoub78; passport_auth_status=0a333a4546fdccebdc386e5ff0cc4973%2C; passport_auth_status_ss=0a333a4546fdccebdc386e5ff0cc4973%2C; sid_guard=7b1ce33d4b8f07eb4921108a3305ad78%7C1797231068%7C5184000%7CFri%2C+12-Feb-2027+06%3A51%3A08+GMT; uid_tt=aa1118d0594deb164cf1b12241f6ef8a; uid_tt_ss=aa1118d0594deb164cf1b12241f6ef8a; sid_tt=7b1ce33d4b8f07eb4921108a3305ad78; sessionid=7b1ce33d4b8f07eb4921108a3305ad78; sessionid_ss=7b1ce33d4b8f07eb4921108a3305ad78; session_tlb_tag=sttt%7C17%7CexzjPUuPB-tJIRCKMwWteP_________PlWrauMIYgkMESYkWjyCD4MO7It_96ekrffQs5jOWavE%3D; is_staff_user=false; has_biz_token=false; sid_ucp_v1=1.0.0-KGQ4MTQ0NTNhZDFmNGM5N2YzMjA1ZTgxYzY4MWNjMzJiZDI3ZDEzNDgKIQiwm9Dq3PW3AxDco_7YBhjvMSAMMKqw9v4FOAJA8QdIBBoCaGwiIDdiMWNlMzNkNGI4ZjA3ZWI0OTIxMTA4YTMzMDVhZDc4; ssid_ucp_v1=1.0.0-KGQ4MTQ0NTNhZDFmNGM5N2YzMjA1ZTgxYzY4MWNjMzJiZDI3ZDEzNDgKIQiwm9Dq3PW3AxDco_7YBhjvMSAMMKqw9v4FOAJA8QdIBBoCaGwiIDdiMWNlMzNkNGI4ZjA3ZWI0OTIxMTA4YTMzMDVhZDc4; is_dbsc=false; x_tt_token=007b1ce33d4b8f07eb4921108a3305ad78018225418f994a5bbe4132980b7767fd3272a51fc499acc50c5062eafecabbad9bee2a3e27ed839c1197bb5233954be072f6faf088203b0f7c979422d29e3db7a6970480397f07e69ead484c0f7fcf63460b7b8b22f7b08d2d425884a7de9925b84997b758dcf35198a6cec2194e50a50ef--0a490a2052983101c3d52022dfe78183709b8e7e0cb9326186db95a9c4005ca600cfa9b21220c10a763a5650b71c8490fb78feae7a302b173a00339d526345d38d7f13b445d418f6b4d309-3.0.4; _bd_ticket_crypt_cookie=hash.7dPusUp8BA969gnMObDBIece5OHsoN3jV0l5QxNxZlM%3D; bd_ticket_guard_ticket=hash.7dPusUp8BA969gnMObDBIece5OHsoN3jV0l5QxNxZlM%3D; bd_ticket_guard_pubKey=%7B%22value%22%3A%22BBvwyvCVFt4oSZtvPSkuR8IL%2BzLanEhT6d5S7w49J3UtPrveEns4sXJ7Byv4yjbOgB1%2BCAPpsburpH%2BQ48TNNJQ%3D%22%2C%22timestamp%22%3A1797231065321%7D; bd_ticket_guard_tssign=%7B%22value%22%3A%22ts.2.5d8ccf771f05ad70591ac785f0a7ca75753cd34c48cccf46353ff2decfdfc896c4fbe87d2319cf05318624ceda14911ca406dedbebeddb2e30fce8d4fa02575d%22%2C%22timestamp%22%3A1797231065321%7D; login_time=1797231065330; publish_badge_show_info=%220%2C0%2C0%2C1797231065757%22; DiscoverFeedExposedAd=%7B%7D; UIFID=ed3eadd74fe8fd7fe8cc39b2f8425a87324d41d3f6a0cfdc014da4c26c654051f95735d07bf95b8d1e73acfd66f27a5d2e5bf7fdddafab6baaaee44b640cc765b1eae2d7759e6b93dec07eaa31be113bbed4cba9aeea1453b16508ffb1988599fe92f596afa684dac06c45f29aeca03f3f2df1a281d8c1e94417e83b571e820be346862f4c02c13ea59a0efc59b3f1711ac07092a332f071fff12f3dd993e0ba; bd_ticket_guard_core_version=My4zLjQw; SelfTabRedDotControl=%5B%5D; is_dash_user=1; bd-ticket-guard-request-tlb-group=none; my_rd=2; is_support_rtm_web_ts=1; web_sign_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ2IjoxLCJpZCI6Ijc3MTkwNDgzMjA3MTQ5OTkzMzgiLCJkIjowLCJzIjoiIiwidHMiOjE3OTcyOTQ2NjB9.wjYYtBkI_0uvH3cIaEPXzyjn5SOk5JNA-pfl_cxElxE; douyin.com; device_web_cpu_core=12; device_web_memory_size=8; architecture=amd64; strategyABtestKey=%221797294658.496%22; ttwid=1%7CfjhnHpLtsZkmCYvueW-ao5o0HdyxevDS52FEwKj7SRo%7C1797294662%7C5c5afd0ff30ac9e3e4b05339d696a06b076aceba620dec3d3a5ff523bf228dfc; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Atrue%2C%22volume%22%3A0.5%7D; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1920%2C%5C%22screen_height%5C%22%3A1080%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A12%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A50%7D%22; FOLLOW_NUMBER_YELLOW_POINT_INFO=%22MS4wLjABAAAAbPIRmDY2pZP6vhJ8VchsBD3OigtfaXQPydeTxmscALnLv8Zk8mYXdBdhqSEzrqAl%2F1797350400000%2F0%2F1797298238215%2F0%22; playRecommendGuideTagCount=10; totalRecommendGuideTagCount=10; biz_trace_id=888eee2a; gulu_source_res=eyJwX2luIjoiNTBhMWExZmI2NDg1MjU5ZjFiNjJiNGMyZTJhMzU1MjFiMTUyYWI4ZTYwYzk3YmFjNWQ5YzgwMTBmZDg1ZTg1ZSJ9; bd-web-sign-page-guard=eyJ0c19zaWduIjoidHMuMi41ZDhjY2Y3NzFmMDVhZDcwNTkxYWM3ODVmMGE3Y2E3NTc1M2NkMzRjNDhjY2NmNDYzNTNmZjJkZWNmZGZjODk2YzRmYmU4N2QyMzE5Y2YwNTMxODYyNGNlZGExNDkxMWNhNDA2ZGVkYmViZWRkYjJlMzBmY2U4ZDRmYTAyNTc1ZCIsIndlYl92ZXJzaW9uIjoiMiIsInJlZV9wdWJsaWNfa2V5IjoiQkJ2d3l2Q1ZGdDRvU1p0dlBTa3VSOElMK3pMYW5FaFQ2ZDVTN3c0OUozVXRQcnZlRW5zNHNYSjdCeXY0eWpiT2dCMStDQVBwc2J1cnBIK1E0OFROTkpRPSIsIndlYl9zaWduX3R5cGUiOiIxIiwiYWVzX3NpZ25fc2FmYXJpIjoiQVFBQlJjSVJGZ2s4ZGV5VGV1UTQzZkxtdGJFNCtwNVRrSmZTdFBrU2NiOTRkZW4rdEl3dTByaTV2NmFZeUFvYkQ0aTlYekZ0aDhKR1dEcGVsY0h4SkswM2ppWFI1b0g4MGNxNmhCOEJacDJjTTgxUWFVbFVtd3VCaDhpdGJPODdvd1E5V2ppNHdjL3FCWVlZaG1rdVloSmhuNTMzeFRnR1YvWE9YdjlXdmtUdjdFc1AiLCJyZXFfY29udGVudCI6InRpY2tldCxkb21haW4sdGltZXN0YW1wIiwicmVxX3NpZ24iOiJlYllTY29ZemZjYXZZajJ4a1FZTnk0ekFnSER5ZlBwZzhDWWNtMSt1ODBBPSIsInRpbWVzdGFtcCI6MTc5NzMwMDI3NiwidF90cnVzdCI6MX0%3D; sdk_source_info=7e276470716a68645a606960273f276364697660272927676c715a6d6069756077273f276364697660272927666d776a68605a607d71606b766c6a6b5a7666776c7571273f275e58272927666a6b766a69605a696c6061273f27636469766027292762696a6764695a7364776c6467696076273f275e582729277672715a646971273f2763646976602729277f6b5a666475273f2763646976602729276d6a6e5a6b6a716c273f2763646976602729276c6b6f5a7f6367273f27636469766027292771273f273c333c363431353536323c3234272927676c715a75776a716a666a69273f2763646976602778; bit_env=xBUMcAM1jNbRIVJfsClPTx9CgCx_TqOwfbUx6iSdZqpHCD4OZIP4Ktdlam5sGD4sYb229GAxTqGH9mA0goTfb0lz-YVBcGK8TIY_8nBcQTaxtPMfLA_SgpdUfLizvd3i4TPxZ-Ks1lZWyj0EMxBtMYZhSmUv16jahiIbneudVfDrPf_uBccmdmhqzk3v6jSl_-3KPR3VN6e7H8Dk7g8AYSxLWk8BK2H22V8I_FdlXjnNtWtNZaJMTPB7KrYNNSGrIfXVPd2a6KEK9ZJHmI9605ev5EohkqtrfuxmE9NnUZEpxDSpO39hGzQGItdpxs2qJmfl97GX7RisTv6iaPDb1s9ZkIEycA89_PBQ2xqF-t5lflXlR0VABs3wWurXUJs5EuuIY6VtijyGqf4hofgtoYLQoNRVU5UTomTS2ZI_8Eq6dTLa5ytpH14QaNonrBBlRY31cEQ0qweF3vWM3WkUDA9UW-wKA_SqzJvnw4ksqvdv_JNB7CUfE6PUfzjuJP55; passport_auth_mix_state=86x8hhr704870adhbf5bv4pjwxzrc8k6; __security_mc_1_s_sdk_crypt_sdk=2e3968d3-471a-872f; __security_mc_1_s_sdk_cert_key=ad302127-48b3-8400; __security_mc_1_s_sdk_sign_data_key_web_protect=a45992ea-463f-9f57; __ac_nonce=06b20a1a900985bf963f3; __ac_signature=_02B4Z6wo00f01k.rL.wAAIDDG2wPuiwJpmJPyytAAPjp13; IsDouyinActive=true; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAAbPIRmDY2pZP6vhJ8VchsBD3OigtfaXQPydeTxmscALnLv8Zk8mYXdBdhqSEzrqAl%2F1797350400000%2F0%2F1797300648861%2F0%22; home_can_add_dy_2_desktop=%221%22; bdtg_rcpt=ixtltf.mxo2ehr91prr.mxo2ehr9.cs.-; odin_tt=e067af853e503939f3d2aa63cbbabf20f2a7ef5467e3034c07d75eac5b14cae80c0d384f7e02afda3fb10df14d95dc79d982d83465c889402f42cd79fa25d164fecaaac2db82fa9f6bff3c8a74e85982",
         "referer":"https://www.douyin.com/user/self?from_tab_name=main&showSubTab=video&showTab=post",
         "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"}
gg = ChromiumPage()
gg.listen.start("douyinvod")

gg.get("https://https://www.douyin.com/user/self?from_tab_name=main&showSubTab=video&showTab=post")
time.sleep(20)

video_pack = None
audio_pack = None

# 收集一小段时间内的媒体包
for _ in range(10):
    pack = gg.listen.wait(timeout=3)
    print(pack)
    if not pack:
        break

    url = pack.url.lower()

    print("监听到：", url[:150])
    print("内容类型：", pack.response.headers.get("Content-Type"))

# 先判断音频，避免把带 mp4a 的地址误判成视频
    if "media-audio" in url or "mp4a" in url or "type=audio" in url:
       audio_pack = pack
       print(">>> 识别为音频")

    elif (
       "douyinvod" in url
       or "media-video" in url
       or "hvc1" in url
       or "type=video" in url
       or "video_mp4" in url
     ):
        video_pack = pack
        print(">>> 识别为画面")
    if video_pack and audio_pack:
        break

if not video_pack:
    print("没找到画面流")
else:
 def download(pack, filename): 
        r = requests.get(
            pack.url,
            headers=headers,
            timeout=30,
            stream=True
        )
        print(filename, r.status_code, r.headers.get("Content-Type"))
        r.raise_for_status()

        ct = r.headers.get("Content-Type", "")
        if "video" not in ct and "audio" not in ct and "octet-stream" not in ct:
            print("警告：可能是错误文本")
            print(r.text[:200])
            return False

        with open(filename, "wb") as f:
            for chunk in r.iter_content(1024 * 1024):
                if chunk:
                    f.write(chunk)
        return True

 v_ok = download(video_pack, "video1/temp_video.mp4")

 a_ok = False
 if audio_pack:
        a_ok = download(audio_pack, "video1/temp_audio.m4a")

 if v_ok and a_ok:
        os.system(
            'ffmpeg -y -i video1/temp_video.mp4 '
            '-i video1/temp_audio.m4a -c copy -shortest '
            'video1/final.mp4'
        )
 elif v_ok:
        print("只有画面，没有声音")