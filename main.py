from pystray import Icon, Menu, MenuItem as Item
from PIL import Image, ImageDraw
import psutil


def create_image(width=64, height=64, color1="black", color2="magenta"):
    # Generate an image and draw a pattern
    image = Image.new("RGB", (width, height), color1)
    dc = ImageDraw.Draw(image)
    dc.rectangle((width // 2, 0, width, height // 2), fill=color2)
    dc.rectangle((0, height // 2, width // 2, height), fill=color2)

    return image


def show_menu(icon):
    try:
        # Send right click message
        icon._on_notify(0, 0x0205)
    except:
        pass


def refresh_champ_select():
    print("Refreshing champ select...")

    client_ux_procs: list[psutil.Process] = []
    for proc in psutil.process_iter(["pid", "name"]):
        if proc.info["name"] == "LeagueClientUxRender.exe":
            client_ux_procs.append(proc)

    # Champ select process should be the most ram intensive one
    champ_select_proc = max(client_ux_procs, key=lambda p: p.memory_info().rss)
    champ_select_proc.kill()


def end_process(icon):
    icon.stop()


def temp(icon, msg="Hello, World!"):
    print(msg)


if __name__ == "__main__":
    menu_items = [
        # Enables menu to be brought up upon left or right click
        Item("", lambda icon: show_menu(icon), default=True, visible=False),
        # Item("example", lambda icon: temp(icon, "Hello!")),
        Item("Refresh Champ Select", refresh_champ_select),
        Item("Exit", end_process),
    ]

    Icon(
        "test",
        create_image(),
        menu=Menu(*menu_items),
    ).run()
