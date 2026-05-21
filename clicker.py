# Battle game
# Click anywhere to spawn soldiers. Soldiers upgrade as they defeat enemies. Gain better soldiers as you defeat enemies.


##Dimensions of my screen
#   Monitor 1:
#   Width: 1920px
#   Height: 1080px
#  
#   Monitor 2:
#   Width: 1920px
#   Height: 1080px
#
#   Laptop:
#   Width: 1920px
#   Height: 1200px
#   StartPosX relative to Mon1: 380px
#   EndPosX relative to Mon1: 2280px
#
#   Totals:
#   Width: 3840
#   Height: 2280
#
#    0 -- -- -- 383 -- -- 1920 -- 2303 -- -- 3840
#    |    _________________  _________________
#    |    |               |  |               |
#    |    |       M1      |  |       M2      |
#    |    |_______________|  |_______________|
#  1080          _________________             
#    |           |               |
#    |           |       M3      |
#    |           |_______________|
#  2280                       



import random

import tkinter as tk, re
from tkinter import ttk
from screeninfo import get_monitors



speed = 5
bgColor = ( 254, 1, 0 )
deltaX = 1
deltaY = 1
catchCount = 0
move_id = None
box = 40

def get_curr_screen_geometry():
    """
    Workaround to get the size of the current screen in a multi-screen setup.

    for m in get_monitors():
    print(str(m))
    
    Returns:
        geometry (str): The standard Tk geometry string.
            [width]x[height]+[left]+[top]
    """
    root = tk.Tk()
    root.update_idletasks()
    root.attributes('-fullscreen', True)
    root.state('iconic')
    geometry = root.winfo_pointerxy()
    root.destroy()
    return geometry

# Helper functions
def rgbClock():
        global bgColor
        red, green, blue = bgColor
        if ( blue == 0 and green < 255 ):
            green += 1
        elif ( green == 255 and red > 0 ):
            red += -1
        elif ( red == 0 and blue < 255 ):
            blue += 1
        elif ( blue == 255 and green > 0 ):
            green += -1
        elif ( green == 0 and red < 255 ):
            red += 1
        elif ( red == 255 and blue > 0 ):
            blue += -1
        bgColor = ( red, green, blue )

        redHex = hex(red)[2:].zfill(2)
        greenHex = hex(green)[2:].zfill(2)
        blueHex = hex(blue)[2:].zfill(2)
        
        return f"#{redHex}{greenHex}{blueHex}"

class TransparentWin(tk.Tk):
    """ Transparent Tkinter Window Class. """

    def __init__(self):
        global move_id
        global box

        tk.Tk.__init__(self)

        #self.Drag = Drag(self)

        # Sets focus to the window.
        self.focus_force()

        # Removes the native window boarder.
        self.overrideredirect(True)

        # Disables resizing of the widget.
        self.resizable(False, False)

        # Places window above all other windows in the window stack.
        self.wm_attributes("-topmost", True)

        # This changes the alpha value (How transparent the window should be).
        # It ranges from 0.0 (completely transparent) to 1.0 (completely opaque).
        self.attributes("-alpha", 0.7)

        startX = random.randint(1,3700)
        startY = random.randint(1,900)

        # The windows overall position on the screen
        self.wm_geometry('+' + str(startX) + '+' + str(startY))

        # Changes the window's color.

        self.bg = "#FF0000"

        self.config(bg=self.bg)

        self.Frame = tk.Frame(self, bg=self.bg)
        self.Frame.pack()

        # Exits the application when the window is right clicked.
        self.Frame.bind('<Button-3>', self.exit)

        
        self.Frame.bind("<Button-1>", self.handle_click)

        # Changes the window's size indirectly.
        self.Frame.configure(width=box, height=box)
        self.after(1000,self.setColor)
        move_id = self.after(500,self.move)

    def exit(self, event):
        self.destroy()

    def position(self):
        _filter = re.compile(r"(\d+)?x?(\d+)?([+-])(\d+)([+-])(\d+)")
        pos = self.winfo_geometry()
        filtered = _filter.search(pos)
        self.X = int(filtered.group(4))
        self.Y = int(filtered.group(6))

        return self.X, self.Y
    
    def setColor(self):
        self.Frame.configure(bg=rgbClock())
        self.after(5,self.setColor)

    def move(self):

        #    0 -- -- -- 383 -- -- 1920 -- 2303 -- -- 3840
        #    |    _________________  _________________
        #    |    |               |  |               |
        #    |    |       M1      |  |       M2      |
        #    |    |_______________|  |_______________|
        #  1080          _________________             
        #    |           |               |
        #    |           |       M3      |
        #    |           |_______________|
        #  2280      

        global deltaX
        global deltaY
        global move_id
        global box
        global speed

        x, y = self.position()

        if ( x > 3840 - (box +1) or x < 1 ):
            deltaX*=-1 
        
        if ( y > 1080 - (box +1) or y < 1 ):
            deltaY*=-1

        x+=deltaX
        y+=deltaY

        self.wm_geometry('+' + str(x) + '+' + str(y))

        move_id = self.after(speed,self.move)

    def handle_click(self,event):
        global catchCount
        global move_id
        global deltaX
        global deltaY
        global speed

        catchCount+=1

        newDelta = random.choice([-1,1])

        deltaX *= newDelta

        newDelta = random.choice([-1,1])

        deltaY *= newDelta

        print("Caught the box!")
        print(f"Current score: {catchCount}")

        self.after_cancel(move_id)
        move_id = None

        newX = random.randint(1,3700)
        newY = random.randint(1,900)

        self.wm_geometry('+' + str(newX) + '+' + str(newY))

        speed = random.randint(1,6)

        move_id = self.after(100,self.move)




    #event.widget.config(bg=setColor())

class Drag:
    """ Makes a window draggable. """

    def __init__(self, par, dissable=None, releasecmd=None):
        self.Par        = par
        self.Dissable   = dissable
        self.ReleaseCMD = releasecmd

        self.Par.bind('<Button-1>', self.relative_position)
        self.Par.bind('<ButtonRelease-1>', self.drag_unbind)

    def relative_position(self, event):
        cx, cy = self.Par.winfo_pointerxy()
        x, y = self.Par.position()
        self.OriX = x
        self.OriY = y
        self.RelX = cx - x
        self.RelY = cy - y
        self.Par.bind('<Motion>', self.drag_wid)

    def drag_wid(self, event):
        cx, cy = self.Par.winfo_pointerxy()
        d = self.Dissable

        if d == 'x':
            x = self.OriX
            y = cy - self.RelY
        elif d == 'y':
            x = cx - self.RelX
            y = self.OriY
        else:
            x = cx - self.RelX
            y = cy - self.RelY

        if x < 0:
            x = 0
        if y < 0:
            y = 0

        self.Par.wm_geometry('+' + str(x) + '+' + str(y))

    def drag_unbind(self, event):
        self.Par.unbind('<Motion>')
        if self.ReleaseCMD != None:
            self.ReleaseCMD()

    def dissable(self):
        self.Par.unbind('<Button-1>')
        self.Par.unbind('<ButtonRelease-1>')
        self.Par.unbind('<Motion>')

class SecondWindow(tk.Toplevel):
    def __init__(self, *args, title="Other Window", **kwargs):
        super().__init__(*args, **kwargs)
         # Removes the native window boarder.
        self.overrideredirect(True)

        # Disables resizing of the widget.
        self.resizable(False, False)

        # Places window above all other windows in the window stack.
        self.wm_attributes("-topmost", True)

        # This changes the alpha value (How transparent the window should be).
        # It ranges from 0.0 (completely transparent) to 1.0 (completely opaque).
        self.attributes("-alpha", 0.7)

        # The windows overall position on the screen
        self.wm_geometry('+' + str(200) + '+' + str(300))
        self.title(title)
        tk.Label(self, font=(None, 20), text= "This is a toplevel window.\n Create this after the main window.").pack(padx=20, pady=20)
        
def __run__():
    #print(get_curr_screen_geometry())
    #SecondWindow()
    TransparentWin().mainloop()


if __name__ == '__main__':
    __run__()

"""
#Create init()
# - Declare variables and load and shuffle deck
root = tk.Tk() 
root.title("Tk Example")
root.minsize(200, 200)  # width, height
root.geometry("800x600")  # width x height
# Create transparent window
root.attributes('-alpha',0.5)
root.overrideredirect(True)

clickX = tk.StringVar()
clickY = tk.StringVar()

clickX.set("0")
clickY.set("0")

startColor = ( 254, 1, 0 )

def rgbClock():
    global startColor
    red, green, blue = startColor
    if ( blue == 0 and green < 255 ):
        green += 1
    elif ( green == 255 and red > 0 ):
        red += -1
    elif ( red == 0 and blue < 255 ):
        blue += 1
    elif ( blue == 255 and green > 0 ):
        green += -1
    elif ( green == 0 and red < 255 ):
        red += 1
    elif ( red == 255 and blue > 0 ):
        blue += -1
    startColor = ( red, green, blue )

    redHex = hex(red)[2:].zfill(2)
    greenHex = hex(green)[2:].zfill(2)
    blueHex = hex(blue)[2:].zfill(2)
    
    return f"#{redHex}{greenHex}{blueHex}"

def setColor(count):
    canvas.configure(bg=rgbClock())
    root.after(5,setColor,count)


def on_drag_start(event):
    widget = event.widget
    widget._drag_start_x = event.x
    widget._drag_start_y = event.y

def on_drag_motion(event):
    widget = event.widget
    dx = widget.winfo_x() - widget._drag_start_x + event.x
    dy = widget.winfo_y() - widget._drag_start_y + event.y
    widget.place(x=dx, y=dy)

def handle_click(event):
    global clickX 
    global clickY 

    clickX.set(str(event.x))
    clickY.set(str(event.y))

    #event.widget.config(bg=setColor())


canvas = tk.Canvas(root, width=600, height=400)
canvas.pack(fill='both', expand=True)
canvas.configure(bg="#ff0000")
root.after(1000,setColor,0)
canvas.bind("<Button-1>", handle_click)

drawCardBtn = ''
stayBtn = ''
deck = []
drawnCanvasCards = []
drawnDeck = []
discardDeck = []
card = "0"
offset = 0

labelX = tk.Label(root, text="X:",font="Helvetica 8")
labelX.place(x=10, y=10)
labelXCord = tk.Label(root, textvariable=clickX,font="Helvetica 8")
labelXCord.place(x=20, y=10)

labelY = tk.Label(root, text="Y:",font="Helvetica 8")
labelY.place(x=10, y=30)
labelYCord = tk.Label(root, textvariable=clickY,font="Helvetica 8")
labelYCord.place(x=20, y=30)


root.mainloop()
"""