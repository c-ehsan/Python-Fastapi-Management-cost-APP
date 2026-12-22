#import libraries and create global variables
from .fastapi_routes_provider import FastApiProvider
from Core.Frontend.dashboard import DashBoardUI



class MainApp:
    def __init__(self):
        self.fastapi=FastApiProvider()
        self.fastapi.create_relative_routes()
        

        ui=DashBoardUI(app=self.fastapi.app,api_provider=self.fastapi)

        ui.setup_frontend()
    def run(self):
        self.fastapi.run()


if __name__=="__main__":
    app=MainApp()
    app.run()




