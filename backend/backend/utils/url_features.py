import re
import tldextract

def extract_url_features(url):

    features = []
#check the lenghth of url
    features.append(len(url))
#count the dot(.)
    features.append(url.count("."))
#count the (-)
    features.append(url.count("-"))
#HTTPS sites are generally trusted (encryption), so if yes thenappends 1 (secure (https) protocol flag)
#if no thab appaend 0 (not secure(http))
    features.append(1 if "https" in url else 0)
#for IP address
    ip_pattern = r'\d+\.\d+\.\d+\.\d+'
    features.append(1 if re.search(ip_pattern, url) else 0)

    ext = tldextract.extract(url)

    features.append(len(ext.subdomain))

    return features