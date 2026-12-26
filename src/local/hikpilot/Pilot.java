package local.hikpilot;
import android.accessibilityservice.*;
import android.content.pm.ActivityInfo;
import android.graphics.*;
import android.view.*;
import android.view.accessibility.AccessibilityEvent;
import static android.view.KeyEvent.*;
import static android.view.WindowManager.LayoutParams.*;

public class Pilot extends AccessibilityService {
    private Cursor cursor;
    private WindowManager wm;
    private String gesture="none";
    protected void dump(java.io.FileDescriptor fd, java.io.PrintWriter out, String[] args){
        out.println("overlay="+(cursor!=null)+" inset="+inset+" sawIme="+sawIme+" keyboard="+keyboard+" mouse="+mouse+" pointer="+x+","+y+" gesture="+gesture+" held="+held+" ticks="+ticks+" peak="+peak);
    }
    private boolean mouse=true, keyboard;
    private int x,y;
    private long nextScroll;
    private final Runnable fade=()->{if(cursor!=null) cursor.setAlpha(0f);};
    class Cursor extends View {
        final Paint pen=new Paint(Paint.ANTI_ALIAS_FLAG);
        Cursor(){super(Pilot.this);}
        protected void onSizeChanged(int w,int h,int ow,int oh){x=w/2;y=h/2;showPointer();}
        protected void onDraw(Canvas canvas){
            pen.setStyle(Paint.Style.STROKE);
            pen.setStrokeWidth(8);pen.setColor(Color.BLACK);canvas.drawCircle(x,y,16,pen);
            pen.setStrokeWidth(4);pen.setColor(Color.CYAN);canvas.drawCircle(x,y,16,pen);
            pen.setStyle(Paint.Style.FILL);canvas.drawCircle(x,y,4,pen);
        }
    }
    private void showPointer(){
        cursor.removeCallbacks(fade);cursor.setAlpha(mouse && !keyboard?1f:0f);
        cursor.invalidate();cursor.postDelayed(fade,5500);
    }
    private int held,ticks,peak;
    private long started;
    private void stopMotion(){
        held=0;
        if(cursor!=null)cursor.removeCallbacks(motion);
    }
    private final Runnable motion=new Runnable(){
        public void run(){
            long elapsed=android.os.SystemClock.uptimeMillis()-started;
            if(held==0 || cursor==null || !mouse || elapsed>=6000){stopMotion();return;}
            int step=elapsed<400?12:elapsed<750?26:48;
            ticks++;
            peak=Math.max(peak,step);
            move(held,step);
            cursor.postDelayed(this,32);
        }
    };
    private boolean sawIme;
    private int inset;
    private void restorePointer(){
        stopMotion();
        keyboard=false;
        mouse=true;
        sawIme=false;
        cursor.removeCallbacks(checkKeyboard);
        showPointer();
    }
    private final Runnable checkKeyboard=new Runnable(){
        final Rect frame=new Rect();
        public void run(){
            if(cursor==null || !keyboard)return;
            cursor.getWindowVisibleDisplayFrame(frame);
            inset=cursor.getHeight()-frame.bottom;
            if(inset>cursor.getHeight()/6)sawIme=true;
            if(sawIme && inset>=0 && inset<cursor.getHeight()/12){
                restorePointer();
                return;
            }
            cursor.postDelayed(this,250);
        }
    };
    private void close(){
        if(cursor!=null)cursor.removeCallbacks(checkKeyboard);
        sawIme=false;
        keyboard=false;
        stopMotion();
        if(cursor!=null){cursor.removeCallbacks(fade);wm.removeViewImmediate(cursor);cursor=null;}
    }
    public void onAccessibilityEvent(AccessibilityEvent e){
        if(e.getEventType()!=AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED)return;
        if(getPackageName().equals(String.valueOf(e.getPackageName())))return;
        String pkg=String.valueOf(e.getPackageName());
        if("com.amazon.tv.ime".equals(pkg)){
            if(cursor!=null){
                stopMotion();
                if(!keyboard)sawIme=false;
                keyboard=true;
                cursor.removeCallbacks(checkKeyboard);
                cursor.post(checkKeyboard);
                cursor.setAlpha(0f);
            }
            return;
        }
        if(!"com.connect.enduser".equals(pkg)){close();return;}
        if(cursor!=null){
            if(keyboard)restorePointer();else showPointer();
            return;
        }
        wm=getSystemService(WindowManager.class);
        WindowManager.LayoutParams p=new WindowManager.LayoutParams(-1,-1,TYPE_ACCESSIBILITY_OVERLAY,
            FLAG_NOT_FOCUSABLE|FLAG_NOT_TOUCHABLE|FLAG_LAYOUT_IN_SCREEN|FLAG_FULLSCREEN,PixelFormat.TRANSLUCENT);
        p.screenOrientation=ActivityInfo.SCREEN_ORIENTATION_LANDSCAPE;
        p.setTitle("HikPilot");
        cursor=new Cursor();mouse=true;wm.addView(cursor,p);
    }
    public void onInterrupt(){close();}
    public void onDestroy(){close();super.onDestroy();}
    protected boolean onKeyEvent(KeyEvent e){
        if(cursor==null || cursor.getWidth()==0)return false;
        int k=e.getKeyCode(),w=cursor.getWidth(),h=cursor.getHeight();
        if(k==KEYCODE_MENU || k==KEYCODE_MEDIA_PLAY_PAUSE || k==KEYCODE_MEDIA_PLAY){
            if(e.getAction()==ACTION_DOWN && e.getRepeatCount()==0){
                if(k==KEYCODE_MENU || keyboard || !mouse)restorePointer();
                else{stopMotion();mouse=false;showPointer();}
            }
            return true;
        }
        if(keyboard){
            if(k==KEYCODE_BACK && e.getAction()==ACTION_UP)restorePointer();
            return false;
        }
        if(!mouse)return false;
        boolean ok=k==KEYCODE_DPAD_CENTER || k==KEYCODE_ENTER;
        boolean scroll=k==KEYCODE_MEDIA_REWIND || k==KEYCODE_MEDIA_FAST_FORWARD;
        if(!ok && !scroll && (k<KEYCODE_DPAD_UP || k>KEYCODE_DPAD_RIGHT))return false;
        if(e.getAction()!=ACTION_DOWN){
            if(k==held)stopMotion();
            return true;
        }
        if(!ok && !scroll){
            if(held!=k){
                stopMotion();
                held=k;
                started=android.os.SystemClock.uptimeMillis();
                ticks=peak=0;
                move(k,16);
                cursor.postDelayed(motion,180);
            }
        }else{
            stopMotion();
            if(scroll || e.getRepeatCount()==0)move(k,0);
        }
        return true;
    }
    private void move(int k,int step){
        int w=cursor.getWidth(),h=cursor.getHeight();
        boolean ok=k==KEYCODE_DPAD_CENTER || k==KEYCODE_ENTER;
        boolean scroll=k==KEYCODE_MEDIA_REWIND || k==KEYCODE_MEDIA_FAST_FORWARD;
        boolean edge=(k==KEYCODE_DPAD_DOWN && y>=h-2)
                  || (k==KEYCODE_DPAD_UP && y<=2);
        boolean horizontal=(k==KEYCODE_DPAD_RIGHT && x>=w-2)
                        || (k==KEYCODE_DPAD_LEFT && x<=2);
        scroll=scroll || edge || horizontal;
        if(k==KEYCODE_DPAD_LEFT)x=Math.max(2,x-step);
        if(k==KEYCODE_DPAD_RIGHT)x=Math.min(w-2,x+step);
        if(k==KEYCODE_DPAD_UP)y=Math.max(2,y-step);
        if(k==KEYCODE_DPAD_DOWN)y=Math.min(h-2,y+step);
        long now=android.os.SystemClock.uptimeMillis();
        if(ok || (scroll && now>=nextScroll)){
            if(scroll)nextScroll=now+(horizontal?850:480);
            Path path=new Path();
            if(horizontal){
                boolean right=k==KEYCODE_DPAD_RIGHT;
                path.moveTo(w*(right?.74f:.26f),y);
                path.lineTo(w*(right?.26f:.74f),y);
            }else if(scroll){
                boolean up=k==KEYCODE_MEDIA_FAST_FORWARD || k==KEYCODE_DPAD_DOWN;
                float sx=Math.max(w*.08f,Math.min(w*.92f,x));
                path.moveTo(sx,up?h*.73f:h*.27f);path.lineTo(sx,up?h*.27f:h*.73f);
            }else path.moveTo(x,y);
            gesture=horizontal?"horizontal pending":"pending";
            if(!dispatchGesture(new GestureDescription.Builder().addStroke(
                new GestureDescription.StrokeDescription(path,0,horizontal?420:scroll?300:65)).build(),new GestureResultCallback(){
                public void onCompleted(GestureDescription g){gesture=horizontal?"horizontal completed":"completed";}
                public void onCancelled(GestureDescription g){gesture="cancelled";}
            },null))gesture="rejected";
        }
        showPointer();
    }
}
