// xnbtex dump <contentdir> <outdir> <nome...> : PNG RGBA exato (premultiplicado, como na GPU) + formato
using System; using System.IO; using System.Windows.Forms;
using Microsoft.Xna.Framework; using Microsoft.Xna.Framework.Graphics; using Microsoft.Xna.Framework.Content;
class S : IServiceProvider, IGraphicsDeviceService { public GraphicsDevice GraphicsDevice{get;set;}
#pragma warning disable 67
 public event EventHandler<EventArgs> DeviceCreated, DeviceDisposing, DeviceReset, DeviceResetting;
#pragma warning restore 67
 public object GetService(Type t){ return t==typeof(IGraphicsDeviceService)?this:null; } }
class P {
 static void Save(GraphicsDevice gd, Texture2D tex, string path){
   var rt=new RenderTarget2D(gd,tex.Width,tex.Height,false,SurfaceFormat.Color,DepthFormat.None);
   gd.SetRenderTarget(rt); gd.Clear(Color.Transparent); var sb=new SpriteBatch(gd);
   sb.Begin(SpriteSortMode.Immediate, BlendState.Opaque, SamplerState.PointClamp, null, null); sb.Draw(tex,Vector2.Zero,Color.White); sb.End();
   gd.SetRenderTarget(null); var px=new Color[rt.Width*rt.Height]; rt.GetData(px);
   var bmp=new System.Drawing.Bitmap(rt.Width,rt.Height,System.Drawing.Imaging.PixelFormat.Format32bppArgb);
   var bd=bmp.LockBits(new System.Drawing.Rectangle(0,0,rt.Width,rt.Height),System.Drawing.Imaging.ImageLockMode.WriteOnly,System.Drawing.Imaging.PixelFormat.Format32bppArgb);
   var raw=new byte[px.Length*4]; for(int i=0;i<px.Length;i++){ raw[i*4]=px[i].B; raw[i*4+1]=px[i].G; raw[i*4+2]=px[i].R; raw[i*4+3]=px[i].A; }
   System.Runtime.InteropServices.Marshal.Copy(raw,0,bd.Scan0,raw.Length); bmp.UnlockBits(bd); bmp.Save(path); rt.Dispose(); }
 [STAThread] static int Main(string[] a){
  var f=new Form(); var pp=new PresentationParameters{BackBufferWidth=64,BackBufferHeight=64,DeviceWindowHandle=f.Handle,IsFullScreen=false};
  var gd=new GraphicsDevice(GraphicsAdapter.DefaultAdapter,GraphicsProfile.HiDef,pp); var s=new S{GraphicsDevice=gd};
  var cm=new ContentManager(s,a[1]); Directory.CreateDirectory(a[2]);
  for(int i=3;i<a.Length;i++){ var n=a[i]; try{ var t=cm.Load<Texture2D>(n); var o=Path.Combine(a[2],n.Replace('/','_').Replace('\\','_')+".png"); Save(gd,t,o); Console.WriteLine(n+"\t"+t.Width+"x"+t.Height+"\t"+t.Format+"\t"+t.LevelCount); } catch(Exception e){ Console.WriteLine(n+"\tERRO "+e.Message); } }
  return 0; } }
