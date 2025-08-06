import urllib.request
import urllib.parse
import json

def convert_currency(amouunt,from_currency,to_currency):
    base_ur1 = "https://api.exchangerate.host/convert"
    query = f"?from={from_currency}&to={to_currency}&amount={amount}"
    url = base_url+query

    try:
        with urllib.request.urlopen(url) as response:
            data = response.read()
            result = json.loads(data)
            if result.get("success",False):
                converted_amount = result["result"]
                print(f"\nConvertedamoount:{converted_amount:.2f}{to_currency}")

            else:
                print("conversion failed.please check your currency codes.")
    except exception as e:
        print(f"error fetching exchange rate:(e)")
def main():
    print("elcome to currency converter using api(no external modules)")
    try:
        amount=float(input("enter amount:"))
        from_currency=input("convert from(e.g.,usd):").strip().upper()
        to_currency=input("convert to(e.g.,INS):").strip().upper()
        convert_currency(amount,from_currency,to_currency)
    except valueerror:
         print("invalid amount.please enter a number.")
if __name__=="__main__":
    main()
                
                    
