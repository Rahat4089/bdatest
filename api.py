import requests
import json
import urllib.parse
from typing import Optional, Dict, Any

class ArkoseCaptchaSolver:
    def __init__(self, proxy_url: Optional[str] = None):
        """
        Initialize the captcha solver with optional proxy
        
        Args:
            proxy_url: Proxy URL (e.g., 'http://user:pass@host:port' or 'socks5://host:port')
        """
        self.proxy_url = proxy_url
        self.proxies = None
        if proxy_url:
            self.proxies = {
                'http': proxy_url,
                'https': proxy_url
            }
    
    def get_initial_token(self) -> str:
        """Get initial bearer token"""
        url = "https://default.any-any.prd.api.discomax.com/token"
        
        params = {
            'realm': "bolt"
        }
        
        headers = {
            'User-Agent': "BEAM-Android/7.0.0 (realme/RMX2189)",
            'Accept': "application/json,application/json",
            'Accept-Encoding': "gzip",
            'accept-charset': "UTF-8",
            'x-disco-client': "ANDROID:11:max:7.0.0",
            'x-disco-params': "realm=bolt,bid=beam,features=ar,rr",
            'x-device-info': "BEAM-Android/7.0.0 (realme/RMX2189; ANDROID/11; 466e868dfff8bf6e/b6746ddc-7bc7-471f-a16c-f6aaf0c34d26)",
            'x-wbd-time-zone': "Asia/Dhaka",
            'x-wbd-preferred-language': "en-US",
            'content-type': "application/json"
        }
        
        response = requests.get(url, params=params, headers=headers, proxies=self.proxies)
        response.raise_for_status()
        data = response.json()
        token = data['data']['attributes']['token']
        return token
    
    def get_arkose_data(self, bearer_token: str) -> str:
        """Get Arkose blob data"""
        url = "https://default.beam-emea.prd.api.discomax.com/users/arkose/data"
        
        payload = {
            "data": {
                "attributes": {
                    "relativePath": "/login",
                    "styleTheme": "hbomax"
                },
                "type": "arkoseDataExchange"
            }
        }
        
        headers = {
            'User-Agent': "BEAM-Android/7.0.0 (realme/RMX2189)",
            'Accept': "application/json,application/json",
            'Accept-Encoding': "gzip",
            'Content-Type': "application/json",
            'accept-charset': "UTF-8",
            'x-disco-client': "ANDROID:11:max:7.0.0",
            'x-disco-params': "realm=bolt,bid=beam,features=ar,rr",
            'x-device-info': "BEAM-Android/7.0.0 (realme/RMX2189; ANDROID/11; 466e868dfff8bf6e/b6746ddc-7bc7-471f-a16c-f6aaf0c34d26)",
            'x-wbd-time-zone': "Asia/Dhaka",
            'x-wbd-preferred-language': "en-US",
            'authorization': f"Bearer {bearer_token}"
        }
        
        response = requests.post(url, data=json.dumps(payload), headers=headers, proxies=self.proxies)
        response.raise_for_status()
        data = response.json()
        blob = data['data']['attributes']['blob']
        return blob
    
    def solve_captcha(self, blob: str) -> str:
        """Solve the Arkose captcha and return the token"""
        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/29.0 Chrome/136.0.0.0 Mobile Safari/537.36',
            'sec-ch-ua-platform': '"Android"',
            'x-ark-esync-value': '1777420800',
            'sec-ch-ua': '"Chromium";v="136", "Samsung Internet";v="29.0", "Not.A/Brand";v="99"',
            'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
            'sec-ch-ua-mobile': '?1',
            'origin': 'https://auth.hbomax.com',
            'sec-fetch-site': 'cross-site',
            'sec-fetch-mode': 'cors',
            'sec-fetch-dest': 'empty',
            'referer': 'https://auth.hbomax.com/',
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
            'priority': 'u=1, i',
        }
        
        encoded_blob = urllib.parse.quote(blob)
        
        data = f'public_key=B0217B00-2CA4-41CC-925D-1EEB57BFFC2F&capi_version=3.7.10&capi_mode=lightbox&style_theme=hbomax&rnd=0.5158143105658853&bda=eyJjdCI6IkNQN1FCNHlVTWsrKzZtNzlCZ1FTRmU4TFZCWjZXSE1kZDRQRGMrNUFMLzY0cXlzbUJETXVtNUk4OWhGSm05bDN0eXdXb0psWklSSTJkL0tkU3dNM3JYV0FMTk42UXRXT1l6TVhCakljU1ppQVo1QjBFNTQxRTJZK1lIaXJ6aXErK3FwOHJQN3d5dUVXR3BXY1luT09MejRXQ2dyZ3RkTVo1dERpVDRxdFNvbnJDTzBiY2hUR283eEttSHhwMFd6enpoNG80NXJ1RXBvOU1pVk4vMndISC9rcGhlL0JScHdJeEFzdnVZRGNWbFVBQXNSVnBlVVR6Yi9oOCtDVG9OU0k1S0ZmendFck1DZzFVdzVjb3d3MkdGLzVETVcvTlVJYW9HN1ZSQStnNFNTWmJJTDhNUXY3YTE4U3IyQ1QxTmhNbnh4ZVBWb1ZtQ1ZLN2ZjQjRWQUVaUjhmOUtPcmFDWWJXczZJM3pTKzJ6Y1FhQm45OHl6WUFvRmowQWxCWUlXdS9INWZXcGxCUStMWTRHK3N4RUxrYUN2bWhLRDk0bFU0TUVQSzRNeUl5U0x1eFVqK1JJYkJWRzZUNzlvaVZTYUF6d0Nmejd3YW5qZ1R1aDhoTFBLRGhrZTRxTVpORnpYMG10YWh1WWppenROMStnZk5BZm5kS3JJWDVGM2NJb0V5Q1p6aXc1UGx6c09LTnRCaDJzNWFvaisxa2RRTStudEhhQ1ZVWFl5Wi8xVlNBVnUrU3R5Mnh5eGY0dVRUbzQ5WGxKaXdOcVprRXdkdU5YbEt5czdac0ZOcVB0MjZKRnpodG9aZko3WTg4RkNjQjNISWlPQityME9OeHlFRStqdzNlNWlmWnFYMVpwK0N6STUvWkRZSG5BelVqNXhwTEZWNmltL2ZDekczU1FqMUdyUkxNek0xYm0vbENxUk1LR3dRdlMxUjY3bG5jMFFxM1NaanpMVFU5TlhzNWkrNEQ0dmZsYWNLRS9yREFGMjJJMmpuQVZKdlZjQlNrNXBoNklWN25sRVZSU05MY0RRaTdWNlNZdzIwdndadkVuT1pobE5mbk4zRFN3LzFMWUdsbjRFaTYzSU1HeXk2WElwRGNrcllsci82TGtlZ3FaZ1RkWlpQaTI3VlY0VkZVc2tlbGE1NzJmajBTTGdCV2pyME01c3kzUEhGODVEaENJWjJIYVlYM1oyZ1hGRStxZTVPaVhDejA4ZitvUlBuKzBqTEljd28ySmZyN2RHNmdLd05waWJ2L1RXWnZxY21uYkYyY2FKcEJWVlQ1WDBjSWdnS2pDRjF0UHl2dS9xYjIxSGNpRE8xSEZuWDRFR2UwUk5aeWFtZTlkZFhmQ1hyODNDMk1ta0ZRVGhXZlJMT3B3ZDlWZzFBRHY1ZmU5d051VW5mT3lqZ0VyckhYdzB3NVYvdzJ3U1c5OC9zUVV6R042dEx3eHFNWXlaOHhPTjZLOWo5UnZNbElsSzlVVWs4dzI4dExhcWgxWWRhektIMHVWMDBrbzhkY2p2UlhveDd1OFRXc0pBUldXczJ1VTNhU05rb1ZCK2tmc1Bwc2dxZlVRRmQ3RlpySTJEVmJqL2w3ZllQUjJudjdiOE94YS9uWUlUTzlXUHJZNUVsL2QwZGhMemJud1c0aGhiUE9yUE14TFNkSjBGbVJ6VlZzTmJ6eHl6VUF2V0c5cTc1VzRyOGhRV1FTWE9CK1R1UFQ1QnBnUERLSGZtL3hHakdVTytaSzlNWnN4T1cwTys4SU55MzA0Q2xMcnNrRWVZSGhES0ZyY09tcU02RUI1bVhYYkVDTlJHekkrOUtyVFdVSENBWmszdm9sSko2dWoyVjVkc3BmM0VLRldCQ3FZc0RNRngvcnVSd2d4SThIZjE1WVg3YVlENVVLTlo3VC9LSWw4VW1DK2FJTDVLaWdUK2NKNkF6bm83ZkRSY1ZwSHVGM3g5QTZKdlhtM1BsRU40SzBnOHpqSS9XenJYS3RCZzRhY3hjWjRQTEtRZWZLcEJ3S045MTlEcFdnOWRITktSYWtISTU2VkJVNTRubXI5T0pwZVN2dnorOUlzRE5JM3ZsZ3BjMWdhdEp2SDBCOGh6SkYwWkI2ZnBDZTJaWUdFZlVmbW4wb1RBNDNCajRaSjk1WEVaVmFLblRhTmpXOEMzcldoWWdRREUrbmJhenM2MlJDZmtFTXQwNzJGbnFuMjU3L09OT3RNS0hkQkc4dWZsQ0ZiZ0FScjhhVzVCc2wyMEh4WExWLzlaVUpQMnpJNjVucnBvTVROU21NaWhTcEJvb1p2NnRjeEY4UDU1VHErRFlBVkhIbEF5bW5ZQURJZ2dWdm9ta2xLMThOYVFiU1VqSzR5cktTaytxcXJUOU9SZFZYUEV4b1F0VDVUVWJ2cmJRUWU4UmlWYUF4RzdxK2U2bFdVSVVzeWhpaVYxcUZQdEg1akNENC9zdnEwSFE1aStrQXAwVEZQa0l5bllXY0VJWkRXcEVhWHJDQnZ3SFFoVjZveHo3YnhHbHVJSVRmWTZsUFNKQXBiQmhhTlh0VkEwcUV4bUxZMFhVa0dLMzMxYUVRUVhKS1VnWmk3WlM5RndwSTg4SFowUTg5b3lKQjZ5amw5TjVMRlh6Wjgyd0Z3KzRPVlBDd3RCaGNYdkRiZ001Vi9pRlBIWUk4RU9ud3BHLzg1d3FWWk10SlRPcDN0VWFKUjlkeS9LbDJaM0lobENzc2pOVjJodGg2c1NuWUhBZDFBYWtCdGdXRGxFVnV2L0dIRkpROUdsVVJGZVcvVjdNQVRWOG9qcERIODhUOVZtY2RISnlhU1ZoSnhHZ1ZHeDVwbmhaYlhjM29NaldzK2ExcVhkOWJvSWZvNDV2dlJqTWtiUEdtYlhoZjk3bkVPWDliV2diSUk3UWdmTnVSbnVNcVY0U0VMR0ZqOG5PdUpTWnVHOVN3K0hmN2g5N1JFSlNBZGs1U1JNWmRPclJ6bm1tdWxHcUlVUjFldWR4TlNLNzVSY205MVdITkJXbTdaVlFFVUZBME9aM0lIRXd1cVFQSXB2TUNpb280VHBHZ2ZDT212TFk4dnNFZEI2K05YZ2l5NHFIUUVvQlRCcmNWU3lVM1lQRTZRZFFYdGxyK3lUTmxtU3B3ejREaTBrR05kRHBWaFlWeGtYZm9QOEh3VEU0T3Btalo3QTJ4S3pWWUMwektXNjQ4TUNsNHpYM2gyWkNxY3l1ZktweExoU2tQZDdDelA2K3FiR2pNOTRlRVVIWkx2dGZUOUNtYnVJaW9WaWs3UG1QMmRTNDJrMDZ2Z3IwWHJmWm05ZEhqNFJwWHZ2VjIvMHcyTXJua1VUQTVQMnJjWUZiaEFIS0YyVmVLbkZkTFB6ZVJyQU5PYTBwNEVlTGNXM2xPYkF1clU4VWpXWEdwVytuNFhkWTVLbmMyUVAxTmNQdE1zdVFTaDdNejRONm9aTGp3ZUpPdlpWK3l4SHY1RExkM3lKQUg1S0RCaWhOUEM5VXowWlM1cXdDZm9FblNyNUNlOFltZzRFbENqSTNrVFRZczhwYUo1YW54UGRzVTQrODBZTUowWER5M0NhV2luNEVxYmo1UkNVUE5leXlvRG1IckZDZ2orMWtERU9tNnM4eFBweUg1a2R2cFlUNlc5Sk83RXFOd0p5SWhGZ1lRMmRtaHNZKzRUQlRVL2RmSFh3S1hnN28xQWNQY1djQ2NDWVRqUnhzWnRaWUFWbnhiQ1hRWkUyRDEvWCs5cjgwS3NnK01wR0E5VGdIdmV6ZHFqOGJiWEh5SlArTEI4cVVmN1dZSFBuR3ZLbThlMWhZampnUXNwc0RlRUN2WHdTSVExNFJJMkZ2WXdtMXo3UlVpbUxXUWlWemtkajh2YWV5YVFDbEtoYjlpRVRpR3pvY1NwQnpSU0JDenM5N0NxQnp5c3pDT1NWSisxNjYxbzZuQXZFWVA0VC9NSEVES1htSUFVWEpvMmg4clJJclErMGtITmdSSjIyUWFTTDIvOFBlR0Q5Qmx6c0tER21qMGJYdWFGZ0hMUExiSkFTMiswUWhia2hwdUVSRXM2QkNJWUQzSzdHbHhOY1VyNjFDWlZEVDhWY0VaWE56cjR4N3NqSmNCUjNSR0cvRW9QSGI5STZBTHFYSFRaUGM3aGRqek5MYTU4TEY2YlcrNlZ6UmozN2dNVkZQNjVRalJpbEYxNlZEM1oySUdTVHdwMFQydVprRzJzaHNPb2kyQUFtWlhPbVp1M1M3YTZXMjQ0ZXRzM1N6U0NtNDIyOHhPTHd3ZFIyeGJGdG52Q1paclZGOTIrVUgrOHJ1ZTBJbmlSa1liNnd0M3AxQi9tNlFFaE4zT3RNOUVyaDhnNDFTS3V1SHZyOEtMQ01HVDRXcTgyejViM0tsQVFkVTRFbzdId1JjN0VuZ3hBM3hUdU05cmF5ZkVSM2ozeW9nTlBmS1BBTHZEWU9UTCtoU1AvbzVsVVhnOEFJZU1DTm43NS9GNVlnY1Q4WThTcHJGZUkrTlY4NEJuNXlPV0RZendQK2lMemdyRUk3Tk5qQWkyVnlDQ2llOVY1M1lIcGtFNWU2eGk3ZUt5Qlh3cjFRcmtkZ0k1bUZ5VkJ1eEdnN2M5L0ZheG1yZVZUM20wNHl0V0lMdWgwUDUzS1VPOVZOR2UzYXR2N0pmQ0YwQy9vNnJWbS9qbTlMVzBrOURHb1hKNTZyall2UTR1K1ZTMnhkdVREQXp0Wlk5OU9JNi83eTdRT3pNNTE5Zk1kY1BFUXNub2hnSEdUMHNWdXpQZUF2elVFOWllVU9mOWQ3N1N3WmNFbkZKemFRdmhOR0VONzBVSG8vTmxndnlnVHhqY01HUFRYT3BHMVdHcis1VUs4MmFxbUZZNTZUSXd0SDE2aXRXc2hJSmFNekczai9yeWhZNXIreUc4bFU4RnNwYXdVVzBVTXhFN0lCck45aFZ4VG4zYk5wc3NQRmpkME9id1ZnWFpKWkFyMTRiRVlCRWZ0ajJ0U0I5K3Y0Zi81VExSdXB6bm9vSnlodjQ3aE9TdDFzaTdvQ21iWEI4UG9BOHdTd3U0citNT2hxakdySVR4ZmVXSEFQNHRubHo1cEtjOWJPRnRnTUFIQ1l4ZWlteXBpRlY5cjVhcFJKeS9wOWcxMG0wZE1JSi9ycGhOTUVPdE5UUTFldWVQRXJ0TTBFL0ZBMW93UGp6d2tOcnZTS3dyYWRFT3dhcFZBZ3g1enBlWTVJRGJDMFc3dVVRSWhzQXNMTlFvYmRXUndHNWFKUjNuOE96WmZPaEtZZHAzSWdtSTkyS1A5YWI3WU9vSnJoTXd5SHJnczAvYWIvRXltZFZDeW9uR3ZVOGthekdreXc0WDVVQXVPZElLYzhWdnZCWDBKR3lDU0djbmR1Y0xJUk11TWRNVlRkRnpoWG04TXRicURWT1lPeU5RVGFXQ043VXNxOTdlWkhLbUtIVTUyVW5rcy9PVGFVR1Y2ZWt3RmU3MFpiOTRHTmZNN0VrSG52Y29Qbm0vRlV4SU05aU1yeUc3bUFheVNpMC92azBOMHhWRm55Z1pETGo3TUZacldxZFdKV2VaMzgzU1pmekIvdGV5SS9QUE9LSm9TQlZIeHRzaGxjak9LdzA2dys5clU3QkdGMlNQUzZrUDdDeDIxUTJXbEhYaEpBM00zMzlucllWMDMydnNNalBKSlkrVGlteXJXWk5uc2FHaDJuNVc4TE1kUWZuSlEyc0hPR1ZucWkzVDI5M24yTGlzVWpOLzBTMzN1eFZVUzNOcklVQmkyQjV4UDdrNm1CV0tCZDdQcmtUUDU0Ukg5RktwcXR2T0YxQzZYQmtFV1Q2eDk5anFZaFhtalZCQWJqdDM3RDk1eTBPZlZLbkUrOGxPbHFLbC9vQmhNbWtheU5qQmlid29qbWIxcXgwZjdNWk5Sd2VXWGVEQndpVHJZNVZQbnVVQ3JJdURyM0lOWUpFdDRESVFxcFVkWUpHTmdGenk1V1ZqQVplby9yN0cwOFg4Qll1MzF1RzNmUm1wQUdFL3Zzald6OGxRdnF6ekltMjRvcVJmejN2ZWVNbWEyWjdtRjNoL2VSYnNTK3ZWaEpaNDRXbW5BSWxCRG5SejZUaGREMHZXaCtkSFB0Yy9XbVlGMnIvNG5YeThibTBGOFRnNDkrUzZ1algyVGRNMm83MXdMRmczcmF0bHNXMFVaS01JK2dyTWYxNG5FTUM5NzNRZVFsT2JZNlZrakFqTkR4S1JmRWNlYVBhRTVpc0JBVHJqOTBkZGR5Vko5cm9Qb1E2SEdPZXZlMXUyN0tBeUxWS0xKamtNdUk4ejMwWFlsbVdxMFJrSFVSYnZNMmNvSGZKL0JqUzk3OXJkeWMyUnNyTU5rVEtodXVkb1E4ejhDWnJUeU9Jc2dSVG4vOHNPZkVONzlnKzI2QURSUzVoY25WSUYzMDZjOElsbFJXZkUrNVZLNDRxOTVLaCtpWkNTSm8wTU1sbFlxU3E5ZEdmZ2JDMnlZRW93TXZiV0V3Q0V2RkowRnJEem5hMTNkekFmMkVXM0F1dG41Q2xmL2FjcnlTVFZYTy9KOG1xWkliaGE3WUZLL1YvQjBtU1FrR01WaHlnQTROa0dTZXg5aDBtSW91RXJybEFTb2l3ZmZuYkxBaVIvcTdQR3JXMXVuRUJBWUVXeTZJMU4wZnY3cnZ4eFZpdW52TWEwUTAvYTV2STkyVW1KN3pWczczR1UyUmQ4WXloSXNWVTcwNFpQa0oreUlGVUFkRHJBSXZTVTAwK1ZyMHJwVloxNUNMN003aDNRZHZTU3NlK3RxNDF1bEdzLzNJT3JvY1hDODJubGhsdHB3Qjc0MWRzY2tWTkpPSjh3MTI3ZVVJNlpMSzhaM3ZUbUhibFRnbklEZVR3L20weG43VTJNMnQ0S21jQW04d2JxVGFseDFZeHZ2OTArT1VVc0N2dzBPYWdVRkRIUzBIYmkvSXA4eHhZM1VWSlJLcGpPcVRsc2NwODlXbnQwUVJud0I0dEg4S2c2NCtyWHh6L2Y4QVhQVmNFby9CSDl6bDJjcVlWMXNlVFJCbGpuNG85T1cxZEVmT0JvNXBWd21lTHRSVmNLb1lCM2FNN0lpYWE1TzBEM3BoWnF3d0JkN0ZnRHBFQndJRU1rVWpiMGgzTjhpbk53S1dwWEVwakI1SmJmVmVzVmVLNnNkRVk0MkwxMzR2U1lKK3Nqek5mY1gvdC9FbngwQ2IrNTFBRWIzelJUekdnYVZXOERUZTV6bHVqUHpBYmVucWtwMGJsZm9lVjBzanZsNTNmSVRxay9OMklUZHpsSmVEZUEyTlVHUWdzOGF2TDQ1eVdWUS9EMTZyaWtrOSsxZFVaY2dZRklzZ0J0WlpQVW80ZjdDVCt6dDV2anJmTkpZSG82K1JpcmdaSVJtWlc0cXlCeXRNdURZaS9IcVREQS9qL3puN0ZzbEIxWmtiNCtHdUxQSU8xcjdiUE5Cb1ZwRTBIalFCZEZTR2dyUVRvbXZOSzdIQUtaV2p6SUpmVmgwQ05jQnhUQkg5eEtPZTdSTXpMakYzc2hxZVZWem1mTFdHcWlhcHhGQjYvTVplSS9UeWRGbzJSejYzMUtoV29UM3ZibEtCcTZISzVTRzN6TGNON1Z4ZHVINXV0N2lGaXhMMzE1bmJBcTRhdVY4cTZJYm10b2piZFl5bnp5bWY5QVlTU1YzQzh5RDB5UVRuYkVHd0Rka0dYZU8remlzNUZLL0VWYTAyalRHYU4reHkzL3BQakk0QStLbVU4SERyNmJ1YzFjVXBzME9VcVVOaWhEcEtJU2R4SmFnQlZBd2xlb3Q4eDN1WHV2Qm1hdTZpN3JlZlYreUQxc1hKN1E1cXI1WUpmazdFT01DOUlkTDlBWXBRUHpmVnNZci9BTFZBcmMzT0Y3dlhIQXcyeHpoQmlJVXhSRlBGN0ZydWwxZ0VKc2N3R0J5Wkt5YVN6KzQ5MDV4ZEhWV1BWcjU0bWhmYm0zSkJlY3FoTldUL3QrNXYwNlBCcnNBYXVrUjR2S0pUZCtRSk9LYUVXSXgvZS8yZlVxMTBPR1VSdCtlZVRTYWhFR2t0WlBOWGx4RHdEOC95QytEQWVoR0I1MzZLVjdZNE4xbXJXaFpMN2pkUEtrdEtWeDdXN29uc1picnFkeklMM3k4eUlsMTU1U0ZnZm1DWTBWekNIZE1MYXNUZzY1SENvRFZxbiIsInMiOiJiYWU0MDYwNDBhOGJjN2RhIiwiaXYiOiJjMmYzYTg3NGViZTk2NzE0YzRiMWM5MzA1OGIxMThjZSJ9&site=null&userbrowser=Mozilla%2F5.0+%28Linux%3B+Android+10%3B+K%29+AppleWebKit%2F537.36+%28KHTML%2C+like+Gecko%29+SamsungBrowser%2F29.0+Chrome%2F136.0.0.0+Mobile+Safari%2F537.36&language=en-US&data[blob]={encoded_blob}'
        
        response = requests.post(
            'https://wbd-api.arkoselabs.com/fc/gt2/public_key/B0217B00-2CA4-41CC-925D-1EEB57BFFC2F',
            headers=headers,
            data=data,
            proxies=self.proxies
        )
        
        response.raise_for_status()
        result = response.json()
        token = result.get('token', '')
        return token
    
    def get_captcha_token(self, custom_payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Main method to get captcha token
        
        Args:
            custom_payload: Optional custom payload to override default values
        
        Returns:
            Dictionary containing the captcha token and status
        """
        try:
            # Get initial bearer token
            bearer_token = self.get_initial_token()
            
            # Get Arkose blob data
            arkose_blob = self.get_arkose_data(bearer_token)
            
            # Solve captcha and get token
            captcha_token = self.solve_captcha(arkose_blob)
            
            if captcha_token:
                return {
                    'success': True,
                    'token': captcha_token,
                    'message': 'Captcha solved successfully'
                }
            else:
                return {
                    'success': False,
                    'token': '',
                    'message': 'Failed to get captcha token'
                }
                
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'token': '',
                'message': f'Request error: {str(e)}'
            }
        except Exception as e:
            return {
                'success': False,
                'token': '',
                'message': f'Unexpected error: {str(e)}'
            }


# Flask API implementation
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/solve-captcha', methods=['POST'])
def solve_captcha_api():
    """
    API endpoint to solve captcha
    
    Expected JSON payload:
    {
        "proxy_url": "http://user:pass@host:port",  // Optional
        "custom_payload": {}  // Optional custom parameters
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON payload provided'
            }), 400
        
        proxy_url = data.get('proxy_url')
        custom_payload = data.get('custom_payload')
        
        # Initialize solver with optional proxy
        solver = ArkoseCaptchaSolver(proxy_url=proxy_url)
        
        # Get captcha token
        result = solver.get_captcha_token(custom_payload=custom_payload)
        
        if result['success']:
            return jsonify({
                'success': True,
                'captcha_token': result['token'],
                'message': result['message']
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': result['message']
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'API error: {str(e)}'
        }), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200


if __name__ == '__main__':
    # Run the API server
    app.run(host='0.0.0.0', port=5000, debug=False)
