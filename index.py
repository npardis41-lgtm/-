
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#17130f">
<title>DRIGO BOOKS | کتاب‌فروشی</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&family=Cormorant+Garamond:wght@500;600;700&display=swap" rel="stylesheet">

<style>
:root{
 --bg:#17130f;--panel:#211b15;--panel2:#2b2118;
 --wood:#68452c;--wood2:#8b603c;--gold:#c9a66b;
 --cream:#f1e4ce;--muted:#b6a48c;--line:#59432e;
 --green:#66775a;--red:#a85c4b;
}
*{box-sizing:border-box}
body{
 margin:0;background:var(--bg);color:var(--cream);
 font-family:"Vazirmatn",sans-serif;transition:.25s;
}
body[dir="ltr"]{font-family:"Cormorant Garamond",serif}
body[dir="ltr"] button,body[dir="ltr"] input,body[dir="ltr"] select{font-family:inherit}
button,input,select{font:inherit}
button{cursor:pointer}
a{color:inherit;text-decoration:none}
.container{width:min(1180px,92%);margin:auto}
.topline{height:4px;background:linear-gradient(90deg,#51351f,var(--gold),#51351f)}
header{
 position:sticky;top:0;z-index:20;background:#17130feF;
 border-bottom:1px solid var(--line);backdrop-filter:blur(15px)
}
.nav{height:76px;display:flex;align-items:center;justify-content:space-between;gap:18px}
.logo{font-family:"Cormorant Garamond",serif;font-size:30px;font-weight:700;letter-spacing:4px;color:var(--gold)}
.logo small{display:block;font:10px "Vazirmatn";letter-spacing:3px;text-align:center;color:var(--muted)}
nav{display:flex;gap:25px;font-size:14px;color:var(--muted)}
nav a:hover{color:var(--gold)}
.actions{display:flex;gap:9px;align-items:center}
.icon-btn,.lang-btn{
 border:1px solid var(--line);background:transparent;color:var(--cream);
 border-radius:9px;padding:9px 12px;position:relative
}
.icon-btn:hover,.lang-btn:hover{border-color:var(--gold);color:var(--gold)}
.count{font-size:10px;background:var(--red);border-radius:20px;padding:2px 6px;margin-inline-start:4px}
.hero{
 min-height:440px;display:grid;grid-template-columns:1.1fr .9fr;
 align-items:center;gap:35px;padding:60px 0 70px
}
.eyebrow{color:var(--gold);font-size:12px;letter-spacing:3px}
.hero h1{font-size:clamp(38px,6vw,67px);line-height:1.25;margin:18px 0}
.hero h1 span{color:var(--gold)}
.hero p{color:var(--muted);line-height:2.2;max-width:530px}
.primary{
 background:var(--gold);color:#21170f;border:0;border-radius:8px;
 padding:13px 22px;font-weight:700;display:inline-block;margin-top:15px
}
.primary:hover{background:#e0c18c}
.hero-art{
 height:320px;position:relative;display:flex;align-items:center;justify-content:center;
 background:radial-gradient(ellipse,#61432955,transparent 70%)
}
.hero-book{
 width:180px;height:245px;background:linear-gradient(110deg,#5d3028,#9a6840);
 border:5px solid #c69b61;box-shadow:18px 20px 35px #0009;
 transform:rotate(-8deg);display:flex;align-items:center;justify-content:center;
 text-align:center;padding:20px;color:#f5dfb9;outline:1px solid #e0bc7c;
 outline-offset:-13px
}
.hero-book strong{font:700 29px "Cormorant Garamond";display:block}
.hero-book small{display:block;margin-top:15px;font-size:10px}
.hero-coffee{position:absolute;bottom:15px;right:13%;font-size:44px}
.hero-cat{position:absolute;bottom:0;left:12%;font-size:48px}
.section-head{display:flex;justify-content:space-between;align-items:end;gap:15px;margin:35px 0 22px}
.section-head h2{font-size:25px;margin:0}
.section-head p{margin:5px 0 0;color:var(--muted);font-size:13px}
.featured{display:grid;grid-template-columns:repeat(3,1fr);gap:17px}
.feature-card{
 background:var(--panel);border:1px solid var(--line);border-radius:13px;
 padding:17px;display:flex;gap:16px;align-items:center
}
.mini-cover{
 width:82px;height:112px;flex-shrink:0;display:grid;place-items:center;
 text-align:center;padding:8px;border:3px double #d0ae76;
 box-shadow:5px 6px 12px #0007;font-size:12px;color:#f8e9ce
}
.feature-card h3{font-size:15px;margin:0 0 5px}
.feature-card p{color:var(--muted);font-size:12px;margin:0 0 10px}
.price{color:var(--gold);font-weight:700}
.toolbar{
 margin:38px 0 25px;padding:17px;background:var(--panel);
 border:1px solid var(--line);border-radius:12px;
 display:flex;gap:12px;flex-wrap:wrap
}
.toolbar input,.toolbar select{
 background:#17130f;color:var(--cream);border:1px solid var(--line);
 border-radius:8px;padding:11px 13px;min-width:150px;flex:1
}
.shelf-section{margin:48px 0 65px;scroll-margin-top:100px}
.shelf-title{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.shelf-title h2{font-size:23px;margin:0}
.shelf-title span{font-size:12px;color:var(--muted)}
.shelf{
 background:linear-gradient(90deg,#382519,#775033 18%,#59391f 50%,#775033 82%,#382519);
 border:7px solid #4a2d1b;border-bottom-width:13px;border-radius:5px;
 padding:20px 16px 14px;box-shadow:0 14px 20px #0006,inset 0 0 20px #211208;
}
.shelf-books{
 display:flex;align-items:end;gap:7px;min-height:190px;
 flex-wrap:wrap;justify-content:flex-start
}
.book{
 width:47px;height:160px;position:relative;border:0;border-radius:3px 5px 2px 2px;
 color:#f6e5c7;box-shadow:inset 4px 0 5px #fff2,inset -4px 0 5px #0005,3px 3px 5px #0008;
 writing-mode:vertical-rl;text-align:center;padding:12px 5px;
 font-size:12px;letter-spacing:1px;transition:transform .25s,filter .2s;
 overflow:hidden;white-space:nowrap;text-overflow:ellipsis
}
.book:before{content:"";position:absolute;top:8px;bottom:8px;left:5px;border-left:1px solid #fff5}
.book:hover{transform:translateY(-13px);filter:brightness(1.2)}
.book.selected{transform:translateY(-17px);outline:2px solid var(--gold);outline-offset:3px}
.book-detail{
 display:grid;grid-template-columns:110px 1fr;gap:18px;
 background:#211a13;color:var(--cream);border:1px solid var(--gold);
 border-radius:10px;padding:17px;margin:18px 0 4px;
 animation:appear .22s ease;max-width:620px
}
@keyframes appear{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
.detail-cover{
 min-height:150px;border:4px double #d5b477;display:grid;place-items:center;
 text-align:center;padding:10px;font-size:14px;box-shadow:5px 7px 13px #0008
}
.detail-info h3{margin:0 0 5px;font-size:20px}
.detail-info .author{color:var(--gold);font-size:13px}
.detail-info p{color:var(--muted);font-size:13px;line-height:1.9}
.detail-bottom{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.small-btn{border:1px solid var(--gold);background:transparent;color:var(--gold);padding:8px 12px;border-radius:7px}
.small-btn:hover{background:var(--gold);color:#21170f}
.shelf-base{height:13px;background:linear-gradient(#9b7049,#4a2b18);margin:0 -16px -14px;box-shadow:0 7px 10px #0007}
.empty{color:var(--muted);padding:35px;text-align:center}
.info-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:15px;margin:60px 0}
.info-card{background:var(--panel);border:1px solid var(--line);padding:23px;border-radius:12px}
.info-card .emoji{font-size:27px}
.info-card h3{margin:12px 0 5px}
.info-card p{font-size:13px;color:var(--muted);line-height:1.9}
footer{border-top:1px solid var(--line);padding:35px 0;color:var(--muted);font-size:13px}
.footer-inner{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
.drawer-bg{position:fixed;inset:0;background:#0009;z-index:40;display:none}
.drawer-bg.show{display:block}
.drawer{
 position:fixed;top:0;bottom:0;inset-inline-end:0;width:min(420px,92vw);
 background:var(--panel);z-index:41;padding:24px;transform:translateX(110%);
 transition:.3s;overflow:auto;border-inline-start:1px solid var(--gold)
}
body[dir="rtl"] .drawer{transform:translateX(110%)}
body[dir="ltr"] .drawer{transform:translateX(110%)}
.drawer.open{transform:translateX(0)}
.drawer-head{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding-bottom:15px}
.drawer-head button{background:none;border:0;color:var(--cream);font-size:24px}
.cart-row{display:flex;justify-content:space-between;gap:12px;padding:15px 0;border-bottom:1px solid var(--line)}
.cart-row small{color:var(--muted)}
.cart-row button{background:none;border:0;color:#d98a77}
.cart-total{display:flex;justify-content:space-between;padding:18px 0;color:var(--gold);font-weight:700}
.checkout{width:100%;padding:12px;background:var(--gold);border:0;border-radius:8px;font-weight:700}
.toast{
 position:fixed;bottom:20px;left:50%;transform:translate(-50%,20px);
 background:#e2c48f;color:#21170f;padding:12px 20px;border-radius:9px;
 z-index:60;opacity:0;pointer-events:none;transition:.25s
}
.toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:800px){
 nav{display:none}.hero{grid-template-columns:1fr;padding:40px 0}
 .hero-art{height:250px}.featured{grid-template-columns:1fr}
 .info-grid{grid-template-columns:1fr}.book{width:39px;height:140px;font-size:10px}
 .shelf-books{min-height:160px}
}
@media(max-width:480px){
 .nav{height:65px}.logo{font-size:25px}
 .hero h1{font-size:39px}.book-detail{grid-template-columns:85px 1fr;padding:12px;gap:12px}
 .detail-cover{min-height:125px}.toolbar input,.toolbar select{min-width:100%}
}
</style>
</head>

<body dir="rtl">
<div class="topline"></div>
<header>
 <div class="container nav">
  <a class="logo" href="#">DRIGO<small>BOOKS & STORIES</small></a>
  <nav>
   <a href="#home" data-fa="خانه" data-en="Home">خانه</a>
   <a href="#featured" data-fa="پیشنهادها" data-en="Featured">پیشنهادها</a>
   <a href="#library" data-fa="کتابخانه" data-en="Library">کتابخانه</a>
   <a href="#about" data-fa="درباره ما" data-en="About">درباره ما</a>
  </nav>
  <div class="actions">
   <button class="lang-btn" onclick="toggleLanguage()">EN / فا</button>
   <button class="icon-btn" onclick="openDrawer('wishlist')" title="Wishlist">♡ <span class="count" id="wishCount">0</span></button>
   <button class="icon-btn" onclick="openDrawer('cart')" title="Cart">♧ <span class="count" id="cartCount">0</span></button>
  </div>
 </div>
</header>

<main class="container">
<section class="hero" id="home">
 <div>
  <div class="eyebrow" data-fa="جایی برای داستان‌های فراموش‌نشدنی" data-en="A HOME FOR UNFORGETTABLE STORIES">جایی برای داستان‌های فراموش‌نشدنی</div>
  <h1 data-fa="هر کتاب،<br><span>یک جهان تازه</span>" data-en="Every book,<br><span>a new world</span>">هر کتاب،<br><span>یک جهان تازه</span></h1>
  <p data-fa="به کتابخانه‌ی DRIGO خوش آمدی؛ جایی میان قفسه‌های چوبی، داستان‌های شگفت‌انگیز و فنجانی قهوه. کتاب بعدی‌ات منتظر توست." data-en="Welcome to the DRIGO library: a place of wooden shelves, wonderful stories, and a warm cup of coffee. Your next book is waiting.">به کتابخانه‌ی DRIGO خوش آمدی؛ جایی میان قفسه‌های چوبی، داستان‌های شگفت‌انگیز و فنجانی قهوه. کتاب بعدی‌ات منتظر توست.</p>
  <a class="primary" href="#library" data-fa="گشت‌وگذار در قفسه‌ها ←" data-en="Explore the shelves →">گشت‌وگذار در قفسه‌ها ←</a>
 </div>
 <div class="hero-art">
  <div class="hero-book"><div><strong>DRIGO<br>BOOKS</strong><small data-fa="کتابخانه‌ای برای خیال" data-en="A LIBRARY FOR IMAGINATION">کتابخانه‌ای برای خیال</small></div></div>
  <div class="hero-coffee">☕</div><div class="hero-cat">🐈</div>
 </div>
</section>

<section id="featured">
 <div class="section-head">
  <div><h2 data-fa="انتخاب‌های کتابدار" data-en="Librarian's Picks">انتخاب‌های کتابدار</h2>
  <p data-fa="چند پیشنهاد ویژه از میان قفسه‌ها" data-en="A few special picks from our shelves">چند پیشنهاد ویژه از میان قفسه‌ها</p></div>
 </div>
 <div class="featured" id="featuredBooks"></div>
</section>

<section id="library">
 <div class="section-head">
  <div><h2 data-fa="کتابخانه‌ی ما" data-en="Our Library">کتابخانه‌ی ما</h2>
  <p data-fa="کتاب موردعلاقه‌ات را از قفسه بیرون بکش." data-en="Pull your next favorite book from the shelf.">کتاب موردعلاقه‌ات را از قفسه بیرون بکش.</p></div>
 </div>
 <div class="toolbar">
  <input id="search" type="search" placeholder="جست‌وجوی نام کتاب یا نویسنده..." oninput="renderShelves()">
  <select id="sort" onchange="renderShelves()">
   <option value="default" data-fa="ترتیب پیش‌فرض" data-en="Default order">ترتیب پیش‌فرض</option>
   <option value="cheap" data-fa="ارزان‌ترین" data-en="Price: low to high">ارزان‌ترین</option>
   <option value="expensive" data-fa="گران‌ترین" data-en="Price: high to low">گران‌ترین</option>
   <option value="name" data-fa="نام کتاب" data-en="Book title">نام کتاب</option>
  </select>
  <select id="availability" onchange="renderShelves()">
   <option value="all" data-fa="همه کتاب‌ها" data-en="All books">همه کتاب‌ها</option>
   <option value="available" data-fa="فقط موجود" data-en="In stock only">فقط موجود</option>
  </select>
 </div>
 <div id="shelves"></div>
</section>

<section class="info-grid" id="about">
 <div class="info-card"><div class="emoji">📦</div><h3 data-fa="ارسال سفارش" data-en="Order delivery">ارسال سفارش</h3><p data-fa="اطلاعات ارسال و تحویل سفارش را می‌توانی هنگام ثبت سفارش مشاهده کنی." data-en="Delivery and shipping details can be shown during checkout.">اطلاعات ارسال و تحویل سفارش را می‌توانی هنگام ثبت سفارش مشاهده کنی.</p></div>
 <div class="info-card"><div class="emoji">📚</div><h3 data-fa="کتاب‌های متنوع" data-en="A world of books">کتاب‌های متنوع</h3><p data-fa="از رمان و فانتزی تا روان‌شناسی، علمی و تاریخی؛ برای هر سلیقه‌ای داستانی داریم." data-en="From novels and fantasy to psychology, science, and history, there is a story for every taste.">از رمان و فانتزی تا روان‌شناسی، علمی و تاریخی؛ برای هر سلیقه‌ای داستانی داریم.</p></div>
 <div class="info-card"><div class="emoji">☕</div><h3 data-fa="گوشه‌ی دنج مطالعه" data-en="A cozy reading corner">گوشه‌ی دنج مطالعه</h3><p data-fa="یک فنجان نوشیدنی، یک کتاب خوب و چند ساعت فاصله گرفتن از شلوغی دنیا." data-en="A warm drink, a good book, and a few quiet hours away from the noise.">یک فنجان نوشیدنی، یک کتاب خوب و چند ساعت فاصله گرفتن از شلوغی دنیا.</p></div>
</section>
</main>

<footer>
 <div class="container footer-inner">
  <div><strong class="logo">DRIGO</strong><p data-fa="داستان بعدی‌ات را پیدا کن." data-en="Find your next story.">داستان بعدی‌ات را پیدا کن.</p></div>
  <div data-fa="© تمامی حقوق برای DRIGO محفوظ است." data-en="© All rights reserved by DRIGO.">© تمامی حقوق برای DRIGO محفوظ است.</div>
 </div>
</footer>

<div class="drawer-bg" id="drawerBg" onclick="closeDrawer()"></div>
<aside class="drawer" id="drawer">
 <div class="drawer-head"><h2 id="drawerTitle">سبد خرید</h2><button onclick="closeDrawer()">×</button></div>
 <div id="drawerContent"></div>
</aside>
<div class="toast" id="toast"></div>

<script>
const books = [
{id:1,genre:"novel",titleFa:"کیمیاگر",titleEn:"The Alchemist",authorFa:"پائولو کوئیلو",authorEn:"Paulo Coelho",price:185000,stock:12,color:"#8b4e35",descFa:"داستان سفر چوپانی جوان که برای یافتن گنجی دوردست راهی سفری فراموش‌نشدنی می‌شود.",descEn:"A young shepherd sets out on an unforgettable journey in search of a distant treasure."},
{id:2,genre:"novel",titleFa:"صد سال تنهایی",titleEn:"One Hundred Years of Solitude",authorFa:"گابریل گارسیا مارکز",authorEn:"Gabriel García Márquez",price:290000,stock:7,color:"#52634a",descFa:"روایتی خیال‌انگیز از چند نسل خانواده‌ای در شهر ماکوندو.",descEn:"A magical tale following several generations of a family in the town of Macondo."},
{id:3,genre:"novel",titleFa:"غرور و تعصب",titleEn:"Pride and Prejudice",authorFa:"جین آستن",authorEn:"Jane Austen",price:210000,stock:9,color:"#76516d",descFa:"داستانی کلاسیک درباره عشق، قضاوت و تفاوت‌های اجتماعی.",descEn:"A classic story of love, judgment, and social differences."},
{id:4,genre:"novel",titleFa:"مردی به نام اوه",titleEn:"A Man Called Ove",authorFa:"فردریک بکمن",authorEn:"Fredrik Backman",price:245000,stock:5,color:"#536d78",descFa:"داستان مردی بداخلاق که اتفاق‌های کوچک زندگی مسیرش را تغییر می‌دهند.",descEn:"A grumpy man finds his life changed by a series of small encounters."},
{id:5,genre:"novel",titleFa:"ملت عشق",titleEn:"The Forty Rules of Love",authorFa:"الیف شافاک",authorEn:"Elif Shafak",price:275000,stock:8,color:"#9a6745",descFa:"دو روایت در دو زمان متفاوت که با عشق و معنای زندگی به هم می‌رسند.",descEn:"Two stories across different eras meet through love and the meaning of life."},

{id:6,genre:"fantasy",titleFa:"هابیت",titleEn:"The Hobbit",authorFa:"جی. آر. آر. تالکین",authorEn:"J. R. R. Tolkien",price:320000,stock:6,color:"#55714c",descFa:"سفر غیرمنتظره بیلبو بگینز به سرزمینی پر از اژدها و ماجراجویی.",descEn:"Bilbo Baggins embarks on an unexpected journey through a world of dragons and adventure."},
{id:7,genre:"fantasy",titleFa:"هری پاتر و سنگ جادو",titleEn:"Harry Potter and the Philosopher's Stone",authorFa:"جی. کی. رولینگ",authorEn:"J. K. Rowling",price:350000,stock:10,color:"#765b38",descFa:"پسری جوان وارد دنیایی جادویی می‌شود و رازهای تازه‌ای کشف می‌کند.",descEn:"A young boy discovers a magical world and secrets about his past."},
{id:8,genre:"fantasy",titleFa:"ارباب حلقه‌ها",titleEn:"The Fellowship of the Ring",authorFa:"جی. آر. آر. تالکین",authorEn:"J. R. R. Tolkien",price:390000,stock:4,color:"#4e6347",descFa:"آغاز سفری بزرگ برای نابودی حلقه‌ای با قدرتی خطرناک.",descEn:"The beginning of an epic quest to destroy a ring of great power."},
{id:9,genre:"fantasy",titleFa:"کتابخانه نیمه‌شب",titleEn:"The Midnight Library",authorFa:"مت هیگ",authorEn:"Matt Haig",price:265000,stock:11,color:"#344d67",descFa:"کتابخانه‌ای میان زندگی‌ها و انتخاب‌هایی که می‌توانستند اتفاق بیفتند.",descEn:"A library between lives, filled with paths that might have been taken."},
{id:10,genre:"fantasy",titleFa:"قصه‌های سرزمین جادویی",titleEn:"Tales of Enchanted Lands",authorFa:"آر. ال. وودز",authorEn:"R. L. Woods",price:230000,stock:3,color:"#76506d",descFa:"مجموعه‌ای از ماجراهای خیال‌انگیز در سرزمین‌هایی ناشناخته.",descEn:"A collection of imaginative adventures in mysterious lands."},

{id:11,genre:"science",titleFa:"جهان در پوست گردو",titleEn:"The Universe in a Nutshell",authorFa:"استیون هاوکینگ",authorEn:"Stephen Hawking",price:310000,stock:6,color:"#354e69",descFa:"نگاهی جذاب و تصویری به مفاهیم پیچیده جهان و فیزیک.",descEn:"An illustrated exploration of the universe and the ideas of modern physics."},
{id:12,genre:"science",titleFa:"انسان خردمند",titleEn:"Sapiens",authorFa:"یووال نوح هراری",authorEn:"Yuval Noah Harari",price:420000,stock:8,color:"#8c563b",descFa:"مروری بر تاریخ انسان و تحول جوامع بشری.",descEn:"A sweeping account of human history and the evolution of societies."},
{id:13,genre:"science",titleFa:"تاریخچه تقریباً همه‌چیز",titleEn:"A Short History of Nearly Everything",authorFa:"بیل برایسون",authorEn:"Bill Bryson",price:375000,stock:5,color:"#5d704c",descFa:"سفری خواندنی در میان کشفیات علمی و شگفتی‌های جهان.",descEn:"A readable journey through scientific discoveries and the wonders of our world."},
{id:14,genre:"science",titleFa:"شش درس آسان",titleEn:"Six Easy Pieces",authorFa:"ریچارد فاینمن",authorEn:"Richard Feynman",price:195000,stock:7,color:"#536c7c",descFa:"مقدمه‌ای روشن و جذاب بر برخی از پایه‌های فیزیک.",descEn:"A clear and engaging introduction to some foundations of physics."},
{id:15,genre:"science",titleFa:"کیهان",titleEn:"Cosmos",authorFa:"کارل سیگن",authorEn:"Carl Sagan",price:330000,stock:4,color:"#343c69",descFa:"سفری شگفت‌انگیز میان ستارگان، علم و تاریخ اندیشه.",descEn:"A remarkable journey through the stars, science, and the history of ideas."},

{id:16,genre:"history",titleFa:"تاریخ جهان",titleEn:"A Little History of the World",authorFa:"ارنست گامبریچ",authorEn:"E. H. Gombrich",price:280000,stock:6,color:"#8b603c",descFa:"روایتی روان و جذاب از رویدادهای مهم تاریخ جهان.",descEn:"An accessible and engaging account of major events in world history."},
{id:17,genre:"history",titleFa:"ایران بین دو انقلاب",titleEn:"Iran Between Two Revolutions",authorFa:"یرواند آبراهامیان",authorEn:"Ervand Abrahamian",price:450000,stock:3,color:"#76513e",descFa:"بررسی تحولات اجتماعی و سیاسی ایران در دوره‌ای مهم.",descEn:"An examination of Iran's social and political transformations."},
{id:18,genre:"history",titleFa:"انسان‌ها در گذر زمان",titleEn:"The Story of Mankind",authorFa:"هندریک ویلم ون لون",authorEn:"Hendrik Willem van Loon",price:260000,stock:9,color:"#6d6549",descFa:"روایتی داستانی از مسیر طولانی تمدن بشری.",descEn:"A narrative journey through the long history of human civilization."},
{id:19,genre:"history",titleFa:"تاریخ مختصر اروپا",titleEn:"A Short History of Europe",authorFa:"سایمون جنکینز",authorEn:"Simon Jenkins",price:300000,stock:5,color:"#5c4d6c",descFa:"مروری فشرده بر تاریخ و دگرگونی‌های اروپا.",descEn:"A concise overview of Europe's history and transformations."},
{id:20,genre:"history",titleFa:"جاده ابریشم",titleEn:"The Silk Roads",authorFa:"پیتر فرانکوپن",authorEn:"Peter Frankopan",price:365000,stock:4,color:"#80603b",descFa:"تاریخی از جهان با تمرکز بر مسیرهای ارتباطی شرق و غرب.",descEn:"A history of the world told through the connections between East and West."},

{id:21,genre:"psychology",titleFa:"تفکر سریع و کند",titleEn:"Thinking, Fast and Slow",authorFa:"دنیل کانمن",authorEn:"Daniel Kahneman",price:340000,stock:8,color:"#536b6a",descFa:"آشنایی با دو شیوه متفاوت تفکر و تصمیم‌گیری انسان.",descEn:"An exploration of the two systems that shape human thought and decisions."},
{id:22,genre:"psychology",titleFa:"قدرت عادت",titleEn:"The Power of Habit",authorFa:"چارلز داهیگ",authorEn:"Charles Duhigg",price:270000,stock:10,color:"#7c5944",descFa:"بررسی شکل‌گیری عادت‌ها و نقش آن‌ها در زندگی روزمره.",descEn:"An exploration of how habits form and influence everyday life."},
{id:23,genre:"psychology",titleFa:"انسان در جست‌وجوی معنا",titleEn:"Man's Search for Meaning",authorFa:"ویکتور فرانکل",authorEn:"Viktor Frankl",price:220000,stock:7,color:"#69704d",descFa:"نگاهی تأمل‌برانگیز به معنا و امید در زندگی انسان.",descEn:"A thoughtful reflection on meaning and hope in human life."},
{id:24,genre:"psychology",titleFa:"هنر شفاف اندیشیدن",titleEn:"The Art of Thinking Clearly",authorFa:"رولف دوبلی",authorEn:"Rolf Dobelli",price:240000,stock:6,color:"#59677c",descFa:"شناخت خطاهای رایج ذهن در قضاوت و تصمیم‌گیری.",descEn:"A guide to common thinking errors in judgment and decision-making."},
{id:25,genre:"psychology",titleFa:"ذهن‌آگاهی",titleEn:"Mindfulness",authorFa:"مارک ویلیامز",authorEn:"Mark Williams",price:255000,stock:5,color:"#71806a",descFa:"آشنایی با توجه آگاهانه و حضور در لحظه.",descEn:"An introduction to mindful attention and being present."},

{id:26,genre:"manga",titleFa:"دفترچه مرگ",titleEn:"Death Note",authorFa:"تسوگومی اوبا",authorEn:"Tsugumi Ohba",price:180000,stock:9,color:"#34313a",descFa:"داستان دفترچه‌ای مرموز که قدرتی غیرمنتظره به صاحبش می‌دهد.",descEn:"A mysterious notebook gives its owner an extraordinary power."},
{id:27,genre:"manga",titleFa:"وان‌پیس",titleEn:"One Piece",authorFa:"ایچیرو اودا",authorEn:"Eiichiro Oda",price:195000,stock:12,color:"#426b79",descFa:"ماجراجویی گروهی از دزدان دریایی در جست‌وجوی گنجی افسانه‌ای.",descEn:"A crew of pirates sets out on an adventure in search of a legendary treasure."},
{id:28,genre:"manga",titleFa:"حمله به تایتان",titleEn:"Attack on Titan",authorFa:"هاجیمه ایسایاما",authorEn:"Hajime Isayama",price:210000,stock:6,color:"#76503d",descFa:"داستان جهانی محصور که رازهای بزرگی در انتظار کشف شدن دارد.",descEn:"A story of a walled world hiding enormous mysteries."},
{id:29,genre:"manga",titleFa:"دفترچه خاطرات یک گربه",titleEn:"The Cat's Diary",authorFa:"میو تاکاهاشی",authorEn:"Mio Takahashi",price:165000,stock:4,color:"#8b7050",descFa:"روایتی لطیف و بامزه از زندگی روزمره از نگاه یک گربه.",descEn:"A sweet and playful look at everyday life through a cat's eyes."},
{id:30,genre:"manga",titleFa:"شهر اشباح",titleEn:"Spirited Away: The Manga",authorFa:"هایائو میازاکی",authorEn:"Hayao Miyazaki",price:225000,stock:7,color:"#526c55",descFa:"ماجرای دختری که وارد دنیایی جادویی و ناشناخته می‌شود.",descEn:"A girl finds herself in a mysterious and magical world."}
];

const genres=[
 {id:"novel",fa:"رمان و ادبیات",en:"Fiction & Literature"},
 {id:"fantasy",fa:"فانتزی و ماجراجویی",en:"Fantasy & Adventure"},
 {id:"science",fa:"علم و دانش",en:"Science & Knowledge"},
 {id:"history",fa:"تاریخ",en:"History"},
 {id:"psychology",fa:"روان‌شناسی و توسعه فردی",en:"Psychology & Self Growth"},
 {id:"manga",fa:"مانگا و کمیک",en:"Manga & Comics"}
];

let lang="fa",selectedBook=null;
let cart=JSON.parse(localStorage.getItem("drigo_cart")||"[]");
let wishlist=JSON.parse(localStorage.getItem("drigo_wishlist")||"[]");

const $=id=>document.getElementById(id);
const text=(fa,en)=>lang==="fa"?fa:en;
const title=b=>lang==="fa"?b.titleFa:b.titleEn;
const author=b=>lang==="fa"?b.authorFa:b.authorEn;
const desc=b=>lang==="fa"?b.descFa:b.descEn;
const money=n=>new Intl.NumberFormat(lang==="fa"?"fa-IR":"en-US").format(n)+(lang==="fa"?" تومان":" Toman");

function toggleLanguage(){
 lang=lang==="fa"?"en":"fa";
 document.documentElement.lang=lang;
 document.documentElement.dir=lang==="fa"?"rtl":"ltr";
 document.body.dir=lang==="fa"?"rtl":"ltr";
 document.querySelectorAll("[data-fa][data-en]").forEach(el=>{
  el.innerHTML=lang==="fa"?el.dataset.fa:el.dataset.en;
 });
 $("search").placeholder=text("جست‌وجوی نام کتاب یا نویسنده...","Search books or authors...");
 $("sort").querySelectorAll("option").forEach(o=>o.textContent=lang==="fa"?o.dataset.fa:o.dataset.en);
 $("availability").querySelectorAll("option").forEach(o=>o.textContent=lang==="fa"?o.dataset.fa:o.dataset.en);
 document.title=lang==="fa"?"DRIGO BOOKS | کتاب‌فروشی":"DRIGO BOOKS | Bookshop";
 renderFeatured();renderShelves();updateCounts();
 if($("drawer").classList.contains("open"))renderDrawer();
}

function renderFeatured(){
 const picks=[books[0],books[8],books[20]];
 $("featuredBooks").innerHTML=picks.map(b=>`
 <article class="feature-card">
  <div class="mini-cover" style="background:${b.color}">${title(b)}</div>
  <div><h3>${title(b)}</h3><p>${author(b)}</p>
  <div class="price">${money(b.price)}</div>
  <button class="small-btn" onclick="selectBook(${b.id})">${text("مشاهده کتاب","View book")}</button></div>
 </article>`).join("");
}

function renderShelves(){
 const q=$("search").value.trim().toLocaleLowerCase();
 const sort=$("sort").value,availability=$("availability").value;
 let html="";
 genres.forEach(g=>{
  let list=books.filter(b=>b.genre===g.id);
  list=list.filter(b=>{
   const hay=(b.titleFa+" "+b.titleEn+" "+b.authorFa+" "+b.authorEn).toLocaleLowerCase();
   return hay.includes(q)&&(availability==="all"||b.stock>0);
  });
  if(sort==="cheap")list.sort((a,b)=>a.price-b.price);
  if(sort==="expensive")list.sort((a,b)=>b.price-a.price);
  if(sort==="name")list.sort((a,b)=>title(a).localeCompare(title(b)));
  html+=`<section class="shelf-section">
   <div class="shelf-title"><h2>${lang==="fa"?g.fa:g.en}</h2><span>${list.length} ${text("کتاب","books")}</span></div>
   <div class="shelf"><div class="shelf-books">
   ${list.map(b=>`<button class="book ${selectedBook===b.id?"selected":""}" style="height:${130+(b.id%4)*12}px;background:linear-gradient(90deg,${b.color},${b.color}cc)" title="${title(b)}" onclick="selectBook(${b.id})">${title(b)}</button>`).join("")}
   </div>
   ${selectedBook&&list.some(b=>b.id===selectedBook)?detailHTML(books.find(b=>b.id===selectedBook)):""}
   <div class="shelf-base"></div></div></section>`;
 });
 $("shelves").innerHTML=html||`<div class="empty">${text("کتابی با این مشخصات پیدا نشد.","No books found.")}</div>`;
}

function detailHTML(b){
 return `<div class="book-detail">
  <div class="detail-cover" style="background:${b.color}">${title(b)}</div>
  <div class="detail-info">
   <h3>${title(b)}</h3><div class="author">${author(b)}</div>
   <p>${desc(b)}</p>
   <div class="detail-bottom">
    <div><div class="price">${money(b.price)}</div><small>${b.stock>0?text("موجود در انبار","In stock"):text("ناموجود","Out of stock")}</small></div>
    <div>
     <button class="small-btn" onclick="toggleWish(${b.id})">${wishlist.includes(b.id)?"♥":"♡"} ${text("علاقه‌مندی","Wishlist")}</button>
     <button class="small-btn" onclick="addToCart(${b.id})" ${b.stock===0?"disabled":""}>${text("افزودن به سبد","Add to cart")}</button>
    </div>
   </div>
  </div>
 </div>`;
}

function selectBook(id){
 selectedBook=selectedBook===id?null:id;
 renderShelves();
 if(selectedBook){
  const el=document.querySelector(".book.selected");
  if(el)el.scrollIntoView({behavior:"smooth",block:"nearest",inline:"nearest"});
 }
}

function updateCounts(){
 $("cartCount").textContent=cart.reduce((s,x)=>s+x.qty,0);
 $("wishCount").textContent=wishlist.length;
 localStorage.setItem("drigo_cart",JSON.stringify(cart));
 localStorage.setItem("drigo_wishlist",JSON.stringify(wishlist));
}

function addToCart(id){
 const b=books.find(x=>x.id===id);if(!b||!b.stock)return;
 const item=cart.find(x=>x.id===id);
 if(item){if(item.qty<b.stock)item.qty++;else return toast(text("بیشتر از موجودی قابل افزودن نیست.","Stock limit reached."));}
 else cart.push({id,qty:1});
 updateCounts();toast(text("به سبد خرید اضافه شد.","Added to cart."));
}

function toggleWish(id){
 wishlist=wishlist.includes(id)?wishlist.filter(x=>x!==id):[...wishlist,id];
 updateCounts();renderShelves();
 toast(text("فهرست علاقه‌مندی‌ها به‌روز شد.","Wishlist updated."));
}

function openDrawer(type){
 $("drawer").classList.add("open");$("drawerBg").classList.add("show");
 $("drawer").dataset.type=type;renderDrawer();
}
function closeDrawer(){
 $("drawer").classList.remove("open");$("drawerBg").classList.remove("show");
}
function renderDrawer(){
 const type=$("drawer").dataset.type;
 const isCart=type==="cart";
 $("drawerTitle").textContent=isCart?text("سبد خرید","Shopping cart"):text("علاقه‌مندی‌ها","Wishlist");
 if(!isCart){
  const items=wishlist.map(id=>books.find(b=>b.id===id)).filter(Boolean);
  $("drawerContent").innerHTML=items.length?items.map(b=>`
   <div class="cart-row"><div><strong>${title(b)}</strong><br><small>${money(b.price)}</small></div>
   <button onclick="toggleWish(${b.id});renderDrawer()">×</button></div>`).join(""):`<p class="empty">${text("هنوز کتابی ذخیره نکرده‌ای.","Your wishlist is empty.")}</p>`;
  return;
 }
 const items=cart.map(x=>({...books.find(b=>b.id===x.id),qty:x.qty})).filter(x=>x.id);
 if(!items.length){$("drawerContent").innerHTML=`<p class="empty">${text("سبد خریدت هنوز خالی است.","Your cart is empty.")}</p>`;return;}
 const total=items.reduce((s,x)=>s+x.price*x.qty,0);
 $("drawerContent").innerHTML=items.map(b=>`
  <div class="cart-row"><div><strong>${title(b)}</strong><br><small>${money(b.price)} × ${b.qty}</small></div>
  <div><button onclick="changeQty(${b.id},-1)">−</button> ${b.qty} <button onclick="changeQty(${b.id},1)">+</button>
  <button onclick="removeCart(${b.id})">×</button></div></div>`).join("")+
  `<div class="cart-total"><span>${text("مجموع","Total")}</span><span>${money(total)}</span></div>
  <button class="checkout" onclick="checkoutDemo()">${text("ادامه سفارش (دمو)","Continue (demo)")}</button>
  <p style="font-size:12px;color:var(--muted);line-height:1.8">${text("این فروشگاه نمونه است؛ پرداخت و ثبت سفارش واقعی فعال نیست.","This is a demo store. Real payment and order processing are not enabled.")}</p>`;
}
function changeQty(id,delta){
 const item=cart.find(x=>x.id===id);if(!item)return;
 const b=books.find(x=>x.id===id);
 item.qty=Math.max(1,Math.min(b.stock,item.qty+delta));
 updateCounts();renderDrawer();
}
function removeCart(id){cart=cart.filter(x=>x.id!==id);updateCounts();renderDrawer();}
function checkoutDemo(){toast(text("این نسخه نمایشی است و پرداخت واقعی ندارد.","Demo only: real checkout is not available."));}
function toast(msg){
 $("toast").textContent=msg;$("toast").classList.add("show");
 setTimeout(()=>$("toast").classList.remove("show"),2200);
}

renderFeatured();
renderShelves();
updateCounts();
</script>
</body>
</html>
