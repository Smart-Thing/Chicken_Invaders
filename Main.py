from Hand_Mouse_Controller import HandMouseController
from Game_Runner import GameRunner
from threading import Thread
import pyautogui # Thêm để lấy kích thước màn hình

def main(game_window_width=1300, game_window_height=1000):
    sw, sh = pyautogui.size() 
    
    # Thiết lập game chạy Fullscreen
    game_runner = GameRunner(
        exe_path=r"D:\SteamLibrary\steamapps\common\Chicken Invaders Universe\CIU.exe", 
        window_title="Chicken Invaders", 
        window_width=sw, 
        window_height=sh
    )
    
    # Chỉnh lại tỷ lệ screen_width để nhận diện tay bao phủ hết màn hình
    # Vì bạn muốn bớt nhạy, hãy thử chia 1.5 thay vì chia 3
    hand_mouse_controller = HandMouseController(screen_width=int(sw/1.5), screen_height=int(sh/1.5))

    game_thread = Thread(target=game_runner.run_game)
    game_thread.start()

    hand_mouse_controller.run()

if __name__ == "__main__":
    main()
