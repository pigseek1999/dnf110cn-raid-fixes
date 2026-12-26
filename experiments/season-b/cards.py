# Apply only to the decoded V4 channelchange10.xui, keeping its original UTF-16LE encoding.
import re,xml.etree.ElementTree as ET
def update(old):
    new=old
    for slot,idx in [('00',3),('01',4)]:
     pos=new.index('ID="STR:seasonslot'+slot+'"');start=new.index('<CNUIControlImage ID="STR:imgBg"',pos);end=new.index('/>',start);s=new[start:end];assert ('AntonRaidReboot_Channel.img' if idx==3 else 'imageIndex="NUM:5"') in s
     x=re.sub('ImagePack="[^"]+"','ImagePack="STR:Interface2/channel/channelselect/raid/RaidChannelSlot.img"',s);x=re.sub('imageIndex="NUM:[0-9]+"',f'imageIndex="NUM:{idx}"',x);new=new[:start]+x+new[end:]
    r=ET.fromstring(new.rstrip('\0'));assert len(r.find('CONTROL/CNTabGroup'))==5
    return new
