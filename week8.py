import json
import urllib.request
import xml.etree.ElementTree as ET

url = 'https://py4e-data.dr-chuck.net/comments_2359851.json'

uh = urllib.request.urlopen(url)
data = uh.read()
info = json.loads(data)
print(info)
sum = 0

for item in info['comments']:
    print(int(item['count']))
    sum = sum + int(item['count'])

# total_count = sum(info['count'] for item in data['comments'])
print(sum)




#
# print('Retrieved',len(data),'characters')
# tree = ET.fromstring(data)
#
# counts = tree.findall('.//count')
# nums = list()
# for result in counts:
#     # Debug print the data :)
#     print(result.text)
#
# print('Count:', len(nums))
# print('Sum:', sum(nums))