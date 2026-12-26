import re,xml.etree.ElementTree as ET

def update(old):
    def adjust(m):
     tag=m[0];key=re.search(r'ID="STR:tab0([1-5])"',tag)[1];left={'1':0,'2':180,'3':240,'4':60,'5':120}[key]
     tag=re.sub(r'ButtonPos="VECTOR:[0-9]+, 0"',f'ButtonPos="VECTOR:{left}, 0"',tag)
     if key=='5':tag=re.sub(r'ButtonName="[^"]*"','ButtonName="STR:追忆·攻坚"',tag)
     return tag
    new,n=re.subn(r'<CNTab [^>]+>',adjust,old);assert n==5
    r=ET.fromstring(new.rstrip(chr(0)));tabs=r.find('CONTROL/CNTabGroup');assert [i.get('ButtonPos') for i in tabs]==[f'VECTOR:{i}, 0' for i in [0,180,240,60,120]];assert tabs[4].get('ButtonName')=='STR:追忆·攻坚';assert new[new.index('<CNUIControlImage ID="STR:imgSeasonRaidBg"'):]==old[old.index('<CNUIControlImage ID="STR:imgSeasonRaidBg"'):]
    return new
