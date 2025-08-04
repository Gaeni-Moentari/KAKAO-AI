from components.Header import *
from components.Main import *
from static import *

load_dotenv()

def main():
    Static.pageConfig()
    Static.pageCss()
    Header()
    Main()

if __name__ == "__main__":
    main()