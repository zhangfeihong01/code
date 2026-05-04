import undetected_chromedriver as uc
import time
import random
import ddddocr
import socket
import os
import sys
import pickle
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
class SafeChrome(uc.Chrome):
    def quit(self):
        try:
            super().quit()
        except OSError:
            pass

def get_chrome_path():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    chrome_path = os.path.join(base_path, 'Chrome\\Application', 'chrome.exe')
    return chrome_path
def check_login(userid, password, host='algzh.cn', port=11111):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)
    try:
        s.connect((host, port))
        send_msg = f"{userid},{password}"
        s.send(send_msg.encode('utf-8'))
        recv_data = s.recv(1024).decode('utf-8').strip()
        return recv_data == 'True'
    except Exception as e:
        print("错误：", e)
        return False
    finally:
        s.close()

class undriver:
    def __init__(self):
        # uc.TARGET_VERSION = 147
        options=uc.ChromeOptions()
        options.binary_location = get_chrome_path()
        options.add_argument("--disable-blink-features=AutomationControlled") 
        options.add_argument("--mute-audio")
        options.add_argument("--headless=new")
        options.add_argument("--enable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")  
        # options.add_argument("--user-data-dir=C:\\temp\\my_app_profile")
        self.driver = uc.Chrome(
            use_subprocess=False,
            driver_executable_path=r".\chromedriver-win64\chromedriver.exe",
            options=options,
            advanced_elements=True,
            enable_cdp_events=True,

            )
        try:
            print("正在增强反检测....")
            with open('stealth.min.js/stealth.min.js', 'r', encoding='utf-8') as f:
                js_script = f.read()
            self.driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {"source": js_script})
            print("反检测js注入成功!!!")
        except FileNotFoundError:
            print("文件没找到")
        except Exception as e:
            print(f"[!] Error injecting stealth script: {e}")
        self.load_cookies2()
    def get(self,url):
        self.driver.get(url)
        print("正在加载页面...")
        WebDriverWait(self.driver, 10).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        print("页面加载完成！")
    def find_id(self,id,mes=False):
        try:
            elem = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, id))
            )
            if mes:print(f"#{id}元素定位完成，可以操作")
            return elem
        except:
            if mes:print(f"#{id}元素没找到，定位失败")
            return False
    def find_xpath(self,xpath,mes=False):
        try:
            elem = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            if mes:print(f"{xpath}元素定位完成，可以操作")
            return elem
        except:
            if mes:print(f"{xpath}元素没找到，定位失败")
            return False
    def find_all_xpath(self,driver,xpath,mes=False):
        try:
            elem = WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.XPATH, xpath))
            )
            if mes:print(f"{xpath}元素定位完成，可以操作")
            return elem
        except:
            if mes:print(f"{xpath}元素没找到，定位失败")
            return False
    
    def safe_input(self,element,text,delay_min=0.08,delay_max=0.2):
        element.click_safe()
        time.sleep(random.uniform(0.1, 0.4))
        for c in text:
            element.send_keys(c)
            time.sleep(random.uniform(delay_min, delay_max))
        time.sleep(random.uniform(0.2, 0.5))
    def safe_click(self,element):
        element.click_safe()
    def yzm(self,em):
        png=em.screenshot_as_png
        ocr = ddddocr.DdddOcr(show_ad=False)
        rs=ocr.classification(png)
        print("code:",rs)
        return rs.upper()

    def save_cookies(self,path="cookies.pkl"):
        with open(path, "wb") as f:
            pickle.dump(self.driver.get_cookies(), f)
        print("Cookie 已保存")
    def load_cookies(self,path="cookies.pkl"):
        if os.path.exists(path):
            with open(path, "rb") as f:
                cookies = pickle.load(f)
            for cookie in cookies:
                self.driver.add_cookie(cookie)
            print("Cookie 已加载")
            return True
        return False
    def load_cookies2(self, path="cookies.pkl"):
        print("正在加载cookie...")
        if not os.path.exists(path):
            return False
        with open(path, "rb") as f:
            cookies = pickle.load(f)
        for cookie in cookies:
            try:
                self.driver.execute_cdp_cmd("Network.setCookie", {
                    "name": cookie["name"],
                    "value": cookie["value"],
                    "domain": cookie.get("domain", "cqcst.leykeji.com"),
                    "path": cookie.get("path", "/"),
                    "secure": cookie.get("secure", False),
                    "httpOnly": cookie.get("httpOnly", False),
                })
            except:
                continue
        print("cookie加载完成!!!")
        return True
    def jd(self,time_list):
        def to_seconds(time_str):
            minute, second = map(int, time_str.split(':'))
            return minute * 60 + second
        current_time = time_list[0]
        total_time = time_list[1]
        current_sec = to_seconds(current_time)
        total_sec = to_seconds(total_time)
        if total_sec == 0:
            return 0.0
        progress = current_sec / total_sec * 100
        return round(progress, 2)
    def video(self,urllist):
        s=True
        self.get(urllist[1])
        play=self.find_xpath('//div[starts-with(@class, "controlbarch")]/div[starts-with(@class, "playch")]')
        if not play:
            return
        while True:
            time.sleep(2)
            s=self.find_xpath('//div[starts-with(@class, "controlbarch")]/div[starts-with(@class, "timetextch")]').text.split(" / ")
            if len(s)!=2:
                continue
            if s[0]==s[1]:
                print(urllist[0],"完成")
                return
            try:
                if play.get_attribute("style")!="width: 38px; height: 38px; float: left; overflow: hidden; cursor: pointer; display: none;":
                    self.safe_click(play)
                    if play.get_attribute("style")!="width: 38px; height: 38px; float: left; overflow: hidden; cursor: pointer; display: none;":
                        self.yzm2()
                else:
                    self.safe_click(play)
            except Exception:
                play=self.find_xpath('//div[starts-with(@class, "controlbarch")]/div[starts-with(@class, "playch")]')
                pass
            times=self.find_xpath('//div[starts-with(@class, "controlbarch")]/div[starts-with(@class, "timetextch")]')
            s=times.text.split(" / ")
            if  len(s)!=2:
                # ActionChains(self.driver).move_to_element(self.find_xpath('//div[starts-with(@class,"ckplayerch")]/div[starts-with(@class, "controlbgbarch")]')).perform()
                continue
            print("课程:",urllist[0],"当前进度:",self.jd(s),"%","当前时间:",s[0],"视频长度:",s[1]) 
            if s[0]==s[1]:
                print(urllist[0],"完成")
                return
    def yzm2(self):
        inputs=self.find_all_xpath(self.driver,"//div[@class='layui-layer-wrap']/div/input")[1]
        # os.system("pause")
        self.safe_input(inputs,self.yzm(self.find_id("codeImg")))
        self.safe_click(self.find_xpath("//div[@class='layui-layer-btn layui-layer-btn-']/a[@class='layui-layer-btn0']"))
    def close(self):
        self.driver.quit()
    def login(self,username,passwd):
        self.safe_input(self.find_id("username"),username)
        self.safe_input(self.find_id("password"),passwd)
        self.safe_input(self.find_id("code"),self.yzm(self.find_id("codeImg")))
        self.safe_click(self.find_id("remember"))
        self.safe_click(self.find_xpath("//div[@class='inpbox']/input[@value='登录']"))
        self.save_cookies()
    def get_nodeurl(self,url,urld):
        # self.load_cookies2()
        urllist=[]
        bl=True
        self.get(url)
        link=self.find_xpath("//div[@class='ncoursecon-intro']/div[@class='btns']/div/a[@class='btn1']").get_attribute("href")
        self.get(link)
        div=self.find_all_xpath(self.driver,"//div[@class='detmain-navs']/div[@class='detmain-navlist']/div")
        for i in div:
            item=self.find_all_xpath(i,".//div[@class='list']/div[@class='item']")
            for j in item:
                a=self.find_all_xpath(j,".//a")
                if a[0].get_attribute("title") in urld[url]:
                    print(f"{a[0].get_attribute('title')}已刷,跳过")
                    continue
                print("课程:",a[0].get_attribute("title"),"链接:",a[0].get_attribute("href"))
                urllist.append([a[0].get_attribute("title"),a[0].get_attribute("href")])
        return urllist

    def get_curlist(self):
        curlist=[]
        div=self.find_all_xpath(self.driver,"//div[@class='user-main']/div[@class='user-course']/div")
        for i in div:
            a=self.find_all_xpath(i,".//div[@class='box']/div[@class='con']/div[@class='name']/a")
            jd=self.find_all_xpath(i,".//div[@class='box']/div[@class='con']/div[@class='progress']/div[@class='txt']")
            curlist.append([a[0].get_attribute("href"),jd[0].text])
            print("课程:",a[0].text,"链接:",a[0].get_attribute("href"))
        return curlist
    def get_ys(self):
        l=[]
        table=self.find_all_xpath(self.driver,"//div[@class='stuelearn-table']/div[@class='yee-dt-box']/div[@class='yee-dt-main']/div[@class='yee-dt-main-wrap']/table/tbody/tr")
        if table==False:
            return l
        for i in table:
            em=self.find_all_xpath(i,".//td")
            if self.find_all_xpath(em[-1],".//span")==False:
                return l
            if self.find_all_xpath(em[-1],".//span")[0].text.strip()=="已学":
                name=em[0].text.strip()
                l.append(name)
        return l

    def get_nodedlist(self,url):
        l={}
        div=self.find_all_xpath(self.driver,"//div[@class='user-main']/div[@class='user-course']/div")
        divs=[]
        for j in div:
            cur=self.find_all_xpath(j,".//div[@class='box']/div[@class='con']/div[@class='name']/a")[0].get_attribute("href")
            a=self.find_all_xpath(j,".//div[@class='box']/div[@class='con']/div[@class='note']/div[@class='status']/a")[0].get_attribute("href")
            divs.append([cur,a])
        for i in divs:
            curlist=[]
            cur=i[0]
            a=i[1]
            self.get(a)
            se=self.find_xpath("//form[@id='searchForm']/select")
            inp=self.find_xpath("//form[@id='searchForm']/input[@value='筛选']")
            select=Select(se)
            select.select_by_value("2")
            self.safe_click(inp)
            curlist+=self.get_ys()
            link=self.find_all_xpath(self.driver,"//div[@class='pagebar-bbs']/div/div[@class='list']/a")
            lp=[]
            for j in link:
                if j.text.isdigit():
                    lp.append(j.text)
            for j in lp:
                print(j)
                lk=self.find_all_xpath(self.driver,"//div[@class='pagebar-bbs']/div/div[@class='list']/a")
                for p in lk:
                    if p.text==j:
                        self.safe_click(p)
                        curlist+=self.get_ys()
                        print(curlist)
                        break

            l[cur]=curlist
            print(l)
            self.get(url)
        return l
    def main(self,url,username,passwd):
        self.get(url)
        try:
            if self.find_xpath("//div[@class='inpbox']/input[@value='登录']")!=False:
                self.login(username,passwd)
        except:
            print("error")
        print("登录成功！")
        urld=self.get_nodedlist(url)
        self.get(url)
        curlist=self.get_curlist()
        for i in curlist:
            ul=self.get_nodeurl(i[0],urld)
            if i[1]=="100%":
                continue
            # print(ul)
            for j in ul:
                self.video(j)
            
if __name__=="__main__":
    # if check_login("tjh","123456"):
    #     print("登录成功")
    # else:
    #     print("登录失败")
    print("有什么问题先看帮助文档")
    d=undriver()
    # d.get("https://cqcst.leykeji.com/user")
    # print(d.get_nodedlist())
    url=input("请输入网课链接:")
    id=input("请输入账号:")
    passwd=input("请输入密码:")
    # if check_login(id,passwd):
    #     print("登录成功")
    # else:
    #     print("登录失败")
    d.main(url,id,passwd)
    os.system("pause")