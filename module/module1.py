import module2 as mx #alias
import platform #system module
from module2 import age #fraction of a module can also be imported
# import module2 #simple module import
mx.name("jishu")
print(platform.system())
print(dir(platform))
age(25)