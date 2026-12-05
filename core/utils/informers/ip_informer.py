import urllib.request
import urllib.error
import json
from typing import Optional, Dict, Any


class IPInfoService:
    BASE_URL = "https://ipwho.is/"

    def __init__(self, ip_address: Optional[str] = None):
        self.ip_address = ip_address

    def get_info(self) -> Dict[str, Any]:
        url = f"{self.BASE_URL}{self.ip_address}" if self.ip_address else self.BASE_URL

        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                raw = json.loads(response.read().decode('utf-8'))

                if not raw.get('success', False):
                    raise ValueError(raw.get('message', 'Unknown error'))

                connection = raw.get('connection', {})
                timezone = raw.get('timezone', {})
                security = raw.get('security', {})

                as_number = None
                if connection.get('asn'):
                    as_number = f"AS{connection.get('asn')}"
                    if connection.get('org'):
                        as_number = f"{as_number} {connection.get('org')}"

                return {
                    'status': 'success',
                    'country': raw.get('country'),
                    'countryCode': raw.get('country_code'),
                    'region': raw.get('region_code'),
                    'regionName': raw.get('region'),
                    'city': raw.get('city'),
                    'zip': raw.get('postal'),
                    'lat': raw.get('latitude'),
                    'lon': raw.get('longitude'),
                    'timezone': timezone.get('id'),
                    'isp': connection.get('isp'),
                    'org': connection.get('org'),
                    'as': as_number,
                    'query': raw.get('ip'),
                    'mobile': security.get('mobile', False),
                    'proxy': security.get('proxy', False),
                    'hosting': security.get('hosting', False),
                }

        except urllib.error.URLError as exc:
            raise ValueError(f"Network error: {exc.reason}") from exc
        except json.JSONDecodeError as exc:
            raise ValueError("Invalid API response") from exc
        except Exception as exc:
            raise ValueError(f"Unexpected error: {str(exc)}") from exc
