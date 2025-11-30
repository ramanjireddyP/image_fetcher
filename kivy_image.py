from kivy.app import App
from kivy.uix.screenmanager import ScreenManager,Screen
from kivy.lang import Builder
import requests
import wikipedia
Builder.load_file('frotend.kv')
class RootWidget(ScreenManager):
    pass

class MyApp(App):
    def build(self):
        return RootWidget()
class MyScreen(Screen):
   def image(self):
       query=self.manager.current_screen.ids.query.text
       headers = {
           "User-Agent": "RamWikiApp/1.0 (https://example.com; ramanjireddy5119@gmail.com)"
          }



       obj=wikipedia.page(query)
       link=obj.images[0]
       req=requests.get(link)
       print(req.status_code)
       print(req.content)
       imagepath="ram1.jpg"
       f=open(imagepath,'wb')
       f.write(req.content)
       f.close()
       self.manager.current_screen.ids.img.source = imagepath


if __name__ == '__main__':
    MyApp().run()


