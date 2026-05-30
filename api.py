from flask import Flask, request, jsonify
import requests
import urllib.parse
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

def solve_captcha(blob, proxy_url=None, payload=None):
    """
    Solve captcha with the provided blob and optional proxy
    
    Args:
        blob: The captcha blob string
        proxy_url: Optional proxy URL in format 'http://user:pass@host:port'
        payload: Optional additional payload parameters (dict)
    
    Returns:
        Raw response from the captcha API
    """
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
    
    # Base data parameters
    data = f'public_key=B0217B00-2CA4-41CC-925D-1EEB57BFFC2F&capi_version=3.7.10&capi_mode=lightbox&style_theme=hbomax&rnd=0.5158143105658853&bda=eyJjdCI6IkNQN1FCNHlVTWsrKzZtNzlCZ1FTRmU4TFZCWjZXSE1kZDRQRGMrNUFMLzY0cXlzbUJETXVtNUk4OWhGSm05bDN0eXdXb0psWklSSTJkL0tkU3dNM3JYV0FMTk42UXRXT1l6TVhCakljU1ppQVo1QjBFNTQxRTJZK1lIaXJ6aXErK3FwOHJQN3d5dUVXR3BXY1luT09MejRXQ2dyZ3RkTVo1dERpVDRxdFNvbnJDTzBiY2hUR283eEttSHhwMFd6enpoNG80NXJ1RXBvOU1pVk4vMndISC9rcGhlL0JScHdJeEFzdnVZRGNWbFVBQXNSVnBlVVR6Yi9oOCtDVG9OU0k1S0ZmendFck1DZzFVdzVjb3d3MkdGLzVETVcvTlVJYW9HN1ZSQStnNFNTWmJJTDhNUXY3YTE4U3IyQ1QxTmhNbnh4ZVBWb1ZtQ1ZLN2ZjQjRWQUVaUjhmOUtPcmFDWWJXczZJM3pTKzJ6Y1FhQm45OHl6WUFvRmowQWxCWUlXdS9INWZXcGxCUStMWTRHK3N4RUxrYUN2bWhLRDk0bFU0TUVQSzRNeUl5U0x1eFVqK1JJYkJWRzZUNzlvaVZTYUF6d0Nmejd3YW5qZ1R1aDhoTFBLRGhrZTRxTVpORnpYMG10YWh1WWppenROMStnZk5BZm5kS3JJWDVGM2NJb0V5Q1p6aXc1UGx6c09LTnRCaDJzNWFvaisxa2RRTStudEhhQ1ZVWFl5Wi8xVlNBVnUrU3R5Mnh5eGY0dVRUbzQ5WGxKaXdOcVprRXdkdU5YbEt5czdac0ZOcVB0MjZKRnpodG9aZko3WTg4RkNjQjNISWlPQityME9OeHlFRStqdzNlNWlmWnFYMVpwK0N6STUvWkRZSG5BelVqNXhwTEZWNmltL2ZDekczU1FqMUdyUkxNek0xYm0vbENxUk1LR3dRdlMxUjY3bG5jMFFxM1NaanpMVFU5TlhzNWkrNEQ0dmZsYWNLRS9yREFGMjJJMmpuQVZKdlZjQlNrNXBoNklWN25sRVZSU05MY0RRaTdWNlNZdzIwdndadkVuT1pobE5mbk4zRFN3LzFMWUdsbjRFaTYzSU1HeXk2WElwRGNrcllsci82TGtlZ3FaZ1RkWlpQaTI3VlY0VkZVc2tlbGE1NzJmajBTTGdCV2pyME01c3kzUEhGODVEaENJWjJIYVlYM1oyZ1hGRStxZTVPaVhDejA4ZitvUlBuKzBqTEljd28ySmZyN2RHNmdLd05waWJ2L1RXWnZxY21uYkYyY2FKcEJWVlQ1WDBjSWdnS2pDRjF0UHl2dS9xYjIxSGNpRE8xSEZuWDRFR2UwUk5aeWFtZTlkZFhmQ1hyODNDMk1ta0ZRVGhXZlJMT3B3ZDlWZzFBRHY1ZmU5d051VW5mT3lqZ0VyckhYdzB3NVYvdzJ3U1c5OC9zUVV6R042dEx3eHFNWXlaOHhPTjZLOWo5UnZNbElsSzlVVWs4dzI4dExhcWgxWWRhektIMHVWMDBrbzhkY2p2UlhveDd1OFRXc0pBUldXczJ1VTNhU05rb1ZCK2tmc1Bwc2dxZlVRRmQ3RlpySTJEVmJqL2w3ZllQUjJudjdiOE94YS9uWUlUTzlXUHJZNUVsL2QwZGhMemJud1c0aGhiUE9yUE14TFNkSjBGbVJ6VlZzTmJ6eHl6VUF2V0c5cTc1VzRyOGhRV1FTWE9CK1R1UFQ1QnBnUERLSGZtL3hHakdVTytaSzlNWnN4T1cwTys4SU55MzA0Q2xMcnNrRWVZSGhES0ZyY09tcU02RUI1bVhYYkVDTlJHekkrOUtyVFdVSENBWmszdm9sSko2dWoyVjVkc3BmM0VLRldCQ3FZc0RNRngvcnVSd2d4SThIZjE1WVg3YVlENVVLTlo3VC9LSWw4VW1DK2FJTDVLaWdUK2NKNkF6bm83ZkRSY1ZwSHVGM3g5QTZKdlhtM1BsRU40SzBnOHpqSS9XenJYS3RCZzRhY3hjWjRQTEtRZWZLcEJ3S045MTlEcFdnOWRITktSYWtISTU2VkJVNTRubXI5T0pwZVN2dnorOUlzRE5JM3ZsZ3BjMWdhdEp2SDBCOGh6SkYwWkI2ZnBDZTJaWUdFZlVmbW4wb1RBNDNCajRaSjk1WEVaVmFLblRhTmpXOEMzcldoWWdRREUrbmJhenM2MlJDZmtFTXQwNzJGbnFuMjU3L09OT3RNS0hkQkc4dWZsQ0ZiZ0FScjhhVzVCc2wyMEh4WExWLzlaVUpQMnpJNjVucnBvTVROU21NaWhTcEJvb1p2NnRjeEY4UDU1VHErRFlBVkhIbEF5bW5ZQURJZ2dWdm9ta2xLMThOYVFiU1VqSzR5cktTaytxcXJUOU9SZFZYUEV4b1F0VDVUVWJ2cmJRUWU4UmlWYUF4RzdxK2U2bFdVSVVzeWhpaVYxcUZQdEg1akNENC9zdnEwSFE1aStrQXAwVEZQa0l5bllXY0VJWkRXcEVhWHJDQnZ3SFFoVjZveHo3YnhHbHVJSVRmWTZsUFNKQXBiQmhhTlh0VkEwcUV4bUxZMFhVa0dLMzMxYUVRUVhKS1VnWmk3WlM5RndwSTg4SFowUTg5b3lKQjZ5amw5TjVMRlh6Wjgyd0Z3KzRPVlBDd3RCaGNYdkRiZ001Vi9pRlBIWUk4RU9ud3BHLzg1d3FWWk10SlRPcDN0VWFKUjlkeS9LbDJaM0lobENzc2pOVjJodGg2c1NuWUhBZDFBYWtCdGdXRGxFVnV2L0dIRkpROUdsVVJGZVcvVjdNQVRWOG9qcERIODhUOVZtY2RISnlhU1ZoSnhHZ1ZHeDVwbmhaYlhjM29NaldzK2ExcVhkOWJvSWZvNDV2dlJqTWtiUEdtYlhoZjk3bkVPWDliV2diSUk3UWdmTnVSbnVNcVY0U0VMR0ZqOG5PdUpTWnVHOVN3K0hmN2g5N1JFSlNBZGs1U1JNWmRPclJ6bm1tdWxHcUlVUjFldWR4TlNLNzVSY205MVdITkJXbTdaVlFFVUZBME9aM0lIRXd1cVFQSXB2TUNpb280VHBHZ2ZDT212TFk4dnNFZEI2K05YZ2l5NHFIUUVvQlRCcmNWU3lVM1lQRTZRZFFYdGxyK3lUTmxtU3B3ejREaTBrR05kRHBWaFlWeGtYZm9QOEh3VEU0T3Btalo3QTJ4S3pWWUMwektXNjQ4TUNsNHpYM2gyWkNxY3l1ZktweExoU2tQZDdDelA2K3FiR2pNOTRlRVVIWkx2dGZUOUNtYnVJaW9WaWs3UG1QMmRTNDJrMDZ2Z3IwWHJmWm05ZEhqNFJwWHZ2VjIvMHcyTXJua1VUQTVQMnJjWUZiaEFIS0YyVmVLbkZkTFB6ZVJyQU5PYTBwNEVlTGNXM2xPYkF1clU4VWpXWEdwVytuNFhkWTVLbmMyUVAxTmNQdE1zdVFTaDdNejRONm9aTGp3ZUpPdlpWK3l4SHY1RExkM3lKQUg1S0RCaWhOUEM5VXowWlM1cXdDZm9FblNyNUNlOFltZzRFbENqSTNrVFRZczhwYUo1YW54UGRzVTQrODBZTUowWER5M0NhV2luNEVxYmo1UkNVUE5leXlvRG1IckZDZ2orMWtERU9tNnM4eFBweUg1a2R2cFlUNlc5Sk83RXFOd0p5SWhGZ1lRMmRtaHNZKzRUQlRVL2RmSFh3S1hnN28xQWNQY1djQ2NDWVRqUnhzWnRaWUFWbnhiQ1hRWkUyRDEvWCs5cjgwS3NnK01wR0E5VGdIdmV6ZHFqOGJiWEh5SlArTEI4cVVmN1dZSFBuR3ZLbThlMWhZampnUXNwc0RlRUN2WHdTSVExNFJJMkZ2WXdtMXo3UlVpbUxXUWlWemtkajh2YWV5YVFDbEtoYjlpRVRpR3pvY1NwQnpSU0JDenM5N0NxQnp5c3pDT1NWSisxNjYxbzZuQXZFWVA0VC9NSEVES1htSUFVWEpvMmg4clJJclErMGtITmdSSjIyUWFTTDIvOFBlR0Q5Qmx6c0tER21qMGJYdWFGZ0hMUExiSkFTMiswUWhia2hwdUVSRXM2QkNJWUQzSzdHbHhOY1VyNjFDWlZEVDhWY0VaWE56cjR4N3NqSmNCUjNSR0cvRW9QSGI5STZBTHFYSFRaUGM3aGRqek5MYTU4TEY2YlcrNlZ6UmozN2dNVkZQNjVRalJpbEYxNlZEM1oySUdTVHdwMFQydVprRzJzaHNPb2kyQUFtWlhPbVp1M1M3YTZXMjQ0ZXRzM1N6U0NtNDIyOHhPTHd3ZFIyeGJGdG52Q1paclZGOTIrVUgrOHJ1ZTBJbmlSa1liNnd0M3AxQi9tNlFFaE4zT3RNOUVyaDhnNDFTS3V1SHZyOEtMQ01HVDRXcTgyejViM0tsQVFkVTRFbzdId1JjN0VuZ3hBM3hUdU05cmF5ZkVSM2ozeW9nTlBmS1BBTHZEWU9UTCtoU1AvbzVsVVhnOEFJZU1DTm43NS9GNVlnY1Q4WThTcHJGZUkrTlY0NEJuNXlPV0RZendQK2lMemdyRUk3Tk5qQWkyVnlDQ2llOVY1M1lIcGtFNWU2eGk3ZUt5Qlh3cjFRcmtkZ0k1bUZ5VkJ1eEdnN2M5L0ZheG1yZVZUM20wNHl0V0lMdWgwUDUzS1VPOVZOR2UzYXR2N0pmQ0YwQy9vNnJWbS9qbTlMVzBrOURHb1hKNTZyall2UTR1K1ZTMnhkdVREQXp0Wlk5OU9JNi83eTdRT3pNNTE5Zk1kY1BFUXNub2hnSEdUMHNWdXpQZUF2elVFOWllVU9mOWQ3N1N3WmNFbkZKemFRdmhOR0VONzBVSG8vTmxndnlnVHhqY01HUFRYT3BHMVdHcis1VUs4MmFxbUZZNTZUSXd0SDE2aXRXc2hJSmFNekczai9yeWhZNXIreUc4bFU4RnNwYXdVVzBVTXhFN0lCck45aFZ4VG4zYk5wc3NQRmpkME9id1ZnWFpKWkFyMTRiRVlCRWZ0ajJ0U0I5K3Y0Zi81VExSdXB6bm9vSnlodjQ3aE9TdDFzaTdvQ21iWEI4UG9BOHdTd3U0citNT2hxakdySVR4ZmVXSEFQNHRubHo1cEtjOWJPRnRnTUFIQ1l4ZWlteXBpRlY5cjVhcFJKeS9wOWcxMG0wZE1JSi9ycGhOTUVPdE5UUTFldWVQRXJ0TTBFL0ZBMW93UGp6d2tOcnZTS3dyYWRFT3dhcFZBZ3g1enBlWTVJRGJDMFc3dVVRSWhzQXNMTlFvYmRXUndHNWFKUjNuOE96WmZPaEtZZHAzSWdtSTkyS1A5YWI3WU9vSnJoTXd5SHJnczAvYWIvRXltZFZDeW9uR3ZVOGthekdreXc0WDVVQXVPZElLYzhWdnZCWDBKR3lDU0djbmR1Y0xJUk11TWRNVlRkRnpoWG04TXRicURWT1lPeU5RVGFXQ043VXNxOTdlWkhLbUtIVTUyVW5rcy9PVGFVR1Y2ZWt3RmU3MFpiOTRHTmZNN0VrSG52Y29Qbm0vRlV4SU05aU1yeUc3bUFheVNpMC92azBOMHhWRm55Z1pETGo3TUZacldxZFdKV2VaMzgzU1pmekIvdGV5SS9QUE9LSm9TQlZIeHRzaGxjak9LdzA2dys5clU3QkdGMlNQUzZrUDdDeDIxUTJXbEhYaEpBM00zMzlucllWMDMydnNNalBKSlkrVGlteXJXWk5uc2FHaDJuNVc4TE1kUWZuSlEyc0hPR1ZucWkzVDI5M24yTGlzVWpOLzBTMzN1eFZVUzNOcklVQmkyQjV4UDdrNm1CV0tCZDdQcmtUUDU0Ukg5RktwcXR2T0YxQzZYQmtFV1Q2eDk5anFZaFhtalZCQWJqdDM3RDk1eTBPZlZLbkUrOGxPbHFLbC9vQmhNbWtheU5qQmlid29qbWIxcXgwZjdNWk5Sd2VXWGVEQndpVHJZNVZQbnVVQ3JJdURyM0lOWUpFdDRESVFxcFVkWUpHTmdGenk1V1ZqQVplby9yN0cwOFg4Qll1MzF1RzNmUm1wQUdFL3Zzald6OGxRdnF6ekltMjRvcVJmejN2ZWVNbWEyWjdtRjNoL2VSYnNTK3ZWaEpaNDRXbW5BSWxCRG5SejZUaGREMHZXaCtkSFB0Yy9XbVlGMnIvNG5YeThibTBGOFRnNDkrUzZ1algyVGRNMm83MXdMRmczcmF0bHNXMFVaS01JK2dyTWYxNG5FTUM5NzNRZVFsT2JZNlZrakFqTkR4S1JmRWNlYVBhRTVpc0JBVHJqOTBkZGR5Vko5cm9Qb1E2SEdPZXZlMXUyN0tBeUxWS0xKamtNdUk4ejMwWFlsbVdxMFJrSFVSYnZNMmNvSGZKL0JqUzk3OXJkeWMyUnNyTU5rVEtodXVkb1E4ejhDWnJUeU9Jc2dSVG4vOHNPZkVONzlnKzI2QURSUzVoY25WSUYzMDZjOElsbFJXZkUrNVZLNDRxOTVLaCtpWkNTSm8wTU1sbFlxU3E5ZEdmZ2JDMnlZRW93TXZiV0V3Q0V2RkowRnJEem5hMTNkekFmMkVXM0F1dG41Q2xmL2FjcnlTVFZYTy9KOG1xWkliaGE3WUZLL1YvQjBtU1FrR01WaHlnQTROa0dTZXg5aDBtSW91RXJybEFTb2l3ZmZuYkxBaVIvcTdQR3JXMXVuRUJBWUVXeTZJMU4wZnY3cnZ4eFZpdW52TWEwUTAvYTV2STkyVW1KN3pWczczR1UyUmQ4WXloSXNWVTcwNFpQa0oreUlGVUFkRHJBSXZTVTAwK1ZyMHJwVloxNUNMN003aDNRZHZTU3NlK3RxNDF1bEdzLzNJT3JvY1hDODJubGhsdHB3Qjc0MWRzY2tWTkpPSjh3MTI3ZVVJNlpMSzhaM3ZUbUhibFRnbklEZVR3L20weG43VTJNMnQ0S21jQW04d2JxVGFseDFZeHZ2OTArT1VVc0N2dzBPYWdVRkRIUzBIYmkvSXA4eHhZM1VWSlJLcGpPcVRsc2NwODlXbnQwUVJud0I0dEg4S2c2NCtyWHh6L2Y4QVhQVmNFby9CSDl6bDJjcVlWMXNlVFJCbGpuNG85T1cxZEVmT0JvNXBWd21lTHRSVmNLb1lCM2FNN0lpYWE1TzBEM3BoWnF3d0JkN0ZnRHBFQndJRU1rVWpiMGgzTjhpbk53S1dwWEVwakI1SmJmVmVzVmVLNnNkRVk0MkwxMzR2U1lKK3Nqek5mY1gvdC9FbngwQ2IrNTFBRWIzelJUekdnYVZXOERUZTV6bHVqUHpBYmVucWtwMGJsZm9lVjBzanZsNTNmSVRxay9OMklUZHpsSmVEZUEyTlVHUWdzOGF2TDQ1eVdWUS9EMTZyaWtrOSsxZFVaY2dZRklzZ0J0WlpQVW80ZjdDVCt6dDV2anJmTkpZSG82K1JpcmdaSVJtWlc0cXlCeXRNdURZaS9IcVREQS9qL3puN0ZzbEIxWmtiNCtHdUxQSU8xcjdiUE5Cb1ZwRTBIalFCZEZTR2dyUVRvbXZOSzdIQUtaV2p6SUpmVmgwQ05jQnhUQkg5eEtPZTdSTXpMakYzc2hxZVZWem1mTFdHcWlhcHhGQjYvTVplSS9UeWRGbzJSejYzMUtoV29UM3ZibEtCcTZISzVTRzN6TGNON1Z4ZHVINXV0N2lGaXhMMzE1bmJBcTRhdVY4cTZJYm10b2piZFl5bnp5bWY5QVlTU1YzQzh5RDB5UVRuYkVHd0Rka0dYZU8remlzNUZLL0VWYTAyalRHYU4reHkzL3BQakk0QStLbVU4SERyNmJ1YzFjVXBzME9VcVVOaWhEcEtJU2R4SmFnQlZBd2xlb3Q4eDN1WHV2Qm1hdTZpN3JlZlYreUQxc1hKN1E1cXI1WUpmazdFT01DOUlkTDlBWXBRUHpmVnNZci9BTFZBcmMzT0Y3dlhIQXcyeHpoQmlJVXhSRlBGN0ZydWwxZ0VKc2N3R0J5Wkt5YVN6KzQ5MDV4ZEhWV1BWcjU0bWhmYm0zSkJlY3FoTldUL3QrNXYwNlBCcnNBYXVrUjR2S0pUZCtRSk9LYUVXSXgvZS8yZlVxMTBPR1VSdCtlZVRTYWhFR2t0WlBOWGx4RHdEOC95QytEQWVoR0I1MzZLVjdZNE4xbXJXaFpMN2pkUEtrdEtWeDdXN29uc1picnFkeklMM3k4eUlsMTU1U0ZnZm1DWTBWekNIZE1MYXNUZzY1SENvRFZxbiIsInMiOiJiYWU0MDYwNDBhOGJjN2RhIiwiaXYiOiJjMmYzYTg3NGViZTk2NzE0YzRiMWM5MzA1OGIxMThjZSJ9&site=null&userbrowser=Mozilla%2F5.0+%28Linux%3B+Android+10%3B+K%29+AppleWebKit%2F537.36+%28KHTML%2C+like+Gecko%29+SamsungBrowser%2F29.0+Chrome%2F136.0.0.0+Mobile+Safari%2F537.36&language=en-US&data[blob]={encoded_blob}'
    
    # Add custom payload parameters if provided
    if payload and isinstance(payload, dict):
        additional_data = '&'.join([f'{k}={urllib.parse.quote(str(v))}' for k, v in payload.items()])
        data += f'&{additional_data}'
    
    # Setup proxies if provided
    proxies = None
    if proxy_url:
        proxies = {
            'http': proxy_url,
            'https': proxy_url
        }
    
    # Make the request
    response = requests.post(
        'https://wbd-api.arkoselabs.com/fc/gt2/public_key/B0217B00-2CA4-41CC-925D-1EEB57BFFC2F',
        headers=headers,
        data=data,
        proxies=proxies
    )
    
    return response


@app.route('/solve_captcha', methods=['POST'])
def api_solve_captcha():
    """
    API endpoint to solve captcha
    
    Expected JSON body:
    {
        "blob": "your_captcha_blob",
        "proxy": "http://user:pass@host:port",  // optional
        "payload": {}  // optional additional parameters
    }
    """
    try:
        # Get JSON data from request
        request_data = request.get_json()
        
        if not request_data or 'blob' not in request_data:
            return jsonify({
                'error': 'Missing required field: blob',
                'success': False
            }), 400
        
        blob = request_data['blob']
        proxy_url = request_data.get('proxy')
        payload = request_data.get('payload')
        
        app.logger.info(f"Solving captcha with blob length: {len(blob)}")
        if proxy_url:
            app.logger.info(f"Using proxy: {proxy_url}")
        
        # Call the solve_captcha function
        response = solve_captcha(blob, proxy_url, payload)
        
        # Return the response
        return jsonify({
            'success': response.status_code == 200,
            'status_code': response.status_code,
            'response_text': response.text,
            'response_headers': dict(response.headers)
        })
        
    except requests.exceptions.ProxyError as e:
        app.logger.error(f"Proxy error: {str(e)}")
        return jsonify({
            'error': f'Proxy connection failed: {str(e)}',
            'success': False
        }), 502
        
    except requests.exceptions.RequestException as e:
        app.logger.error(f"Request error: {str(e)}")
        return jsonify({
            'error': f'Request failed: {str(e)}',
            'success': False
        }), 500
        
    except Exception as e:
        app.logger.error(f"Unexpected error: {str(e)}")
        return jsonify({
            'error': f'Internal server error: {str(e)}',
            'success': False
        }), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Captcha Solver API'
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
