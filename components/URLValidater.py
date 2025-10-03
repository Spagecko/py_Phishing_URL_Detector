from urllib.parse import urlparse
import re

#this function should only see if the URL is in a Valid Format 
def validate_Url(url):

    if not isinstance(url, str):
        return (False, None, "URL must be a string")
    
    if not url or url.strip() == "":
        return (False, None, "URL cannot be empty")
    
    if ' ' in url:
        return (False, None, "URL cannot contain spaces")
    
    try:
        result = urlparse(url)
    except Exception as e:
        return (False, None, f"Failed to parse URL: {str(e)}")
    
    valid_schemes = ['http', 'https', 'ftp', 'ftps']
    if not result.scheme:
        return (False, result, "URL must have a scheme (http, https, ftp, ftps)")
    if result.scheme.lower() not in valid_schemes:
        return (False, result, f"Invalid scheme '{result.scheme}'. Must be one of: {', '.join(valid_schemes)}")
    
    if not result.netloc:
        return (False, result, "URL must have a domain")
    
    domain_pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9\-\.]*[a-zA-Z0-9])?(:[0-9]+)?$'
    if not re.match(domain_pattern, result.netloc):
        return (False, result, f"Invalid domain format: {result.netloc}")

    return (True, result, None)