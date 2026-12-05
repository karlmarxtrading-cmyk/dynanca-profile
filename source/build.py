"""Build the bilingual static site from the audited baseline and local marketing assets."""
from pathlib import Path
from html import escape
import argparse, base64, hashlib, json, shutil
from lxml import html, etree

SOURCE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--dist',type=Path,default=SOURCE.parent/'dist')
parser.add_argument('--media',type=Path,default=SOURCE.parent/'media-published')
args=parser.parse_args()
out=args.dist.resolve()
out.mkdir(parents=True,exist_ok=True)
shutil.copytree(SOURCE/'baseline',out,dirs_exist_ok=True)
shutil.copytree(args.media,out/'assets/media',dirs_exist_ok=True)
catalog=json.loads((SOURCE/'catalog.json').read_text(encoding='utf-8'))
def asset(name):
    path=SOURCE/name
    label=path.stem+'-'+hashlib.sha256(path.read_bytes()).hexdigest()[:12]+path.suffix
    shutil.copyfile(path,out/'assets'/label)
    return '/assets/'+label
css=asset('gallery.css');js=asset('gallery.js')
groups=[
 ('math','mathematics','MAT','Matematika','Mathematics','https://dynanca.laravel.cloud/',('Jelajahi topik, temukan bank aljabar, dan baca panduan sebelum memulai latihan.','Browse the topics, find an algebra question bank and read the guide before practising.'),'MAT-S03','MAT-S09'),
 ('python','python','PY','Python','Python','https://dynanca-user.mursofi1.workers.dev/',('Ikuti materi dasar, jalankan contoh kode, lalu periksa pemahaman lewat latihan.','Follow a lesson, run a code example and check your understanding with a practice question.'),'PY-S05','PY-S08'),
 ('philosophy','philosophy','FIL','BUKAN FILSUF','BUKAN FILSUF','https://filsafat-pemula.laravel.cloud/',('Kenali latihan argumentasi BUKAN FILSUF. Panduan publik menjelaskan cara memulai dan bagaimana respons belajar disimpan.','Explore BUKAN FILSUF’s approach to argumentation. Its public guide explains how to get started and where study responses are saved.'),'FIL-S01','FIL-S09'),
 ('paper','paperforma','PF','PaperForma','PaperForma','https://ai-to-html.laravel.cloud/',('Bandingkan sumber Markdown dengan hasilnya. Lihat bagaimana tabel dan rumus tampil di halaman sebelum dokumen diekspor.','Compare the Markdown source with the finished page. See how tables and equations look before exporting a document.'),'PF-S06','PF-S09'),
 ('novel','novel-helper','NOV','Novel Helper','Novel Helper','https://novel.laravel.cloud/',('Telusuri bab, sunting adegan, dan simpan catatan tokoh di samping naskah.','Browse chapters, edit a scene and keep character notes beside your manuscript.'),'NOV-S05','NOV-S09'),
 ('ptn','ptn-2027','PTN','Prediksi Soal PTN 2027','PTN 2027 Practice & Predictions','https://sukses-ptn.laravel.cloud/',('Coba alur latihan UTBK dari pemilihan paket sampai pembahasan jawaban. Contoh ini direkam di aplikasi latihan publik Dynanca.','Follow a UTBK practice session from choosing a set to reviewing an answer. These examples were recorded in Dynanca’s public practice app.'),'PTN-S04','PTN-S08'),
]
methods=[('BCA','Malvin Gandi','8705485387','IDR'),('ANZ Bank','Malvin Gandi','06-0323-0820265-00','NZD'),('BCA','Mursofi','553-088-7962','IDR')]
meta=['Kenali enam aplikasi Dynanca untuk matematika, Python, filsafat, dokumen, penulisan novel, dan persiapan PTN. Jelajahi galeri dan demo setiap produk.','Explore six Dynanca apps for mathematics, Python, philosophy, documents, novel writing and university entrance practice. View each product’s screenshots and demos.']
def parse(markup):return html.fragment_fromstring(markup)
def image(row,lang,sizes,cls=''):
    variants=sorted((int(k),v) for k,v in row['sizes'].items())
    src=next((v for w,v in variants if w>=700),variants[-1][1])
    srcset=', '.join(f'/assets/media/{v} {w}w' for w,v in variants)
    return f'<noscript data-lazy-media><img class="{cls}" src="/assets/media/{src}" srcset="{srcset}" sizes="{sizes}" width="{row["w"]}" height="{row["h"]}" loading="lazy" decoding="async" alt="{escape(row[lang+"_text"],quote=True)}"></noscript>'
def shot(row,lang,sizes):
    cap=escape(row[lang+'_text'])
    label=('Perbesar gambar' if lang=='id' else 'Enlarge image')+' · '+cap
    return f'<figure class="shot {"portrait" if row["w"]<row["h"] else "wide"}"><a data-enlarge="" href="/assets/media/{row["file"]}" aria-label="{label}">{image(row,lang,sizes)}</a><figcaption>{cap}</figcaption></figure>'
def film(row,lang):
    cap=escape(row[lang+'_text']);tracks=''
    for loc,label in [('id','Bahasa Indonesia'),('en','English')]:
        default=' default' if loc==lang else ''
        tracks+=f'<track kind="captions" srclang="{loc}" label="{label}" src="/assets/media/{row[loc+"_track"]}"{default}>'
    return f'<figure class="film"><div class="film-player"><noscript data-lazy-media><video id="clip-{row["id"].lower()}" aria-label="{cap}" controls playsinline loading="lazy" preload="none" width="{row["w"]}" height="{row["h"]}" poster="/assets/media/{row["poster"]}"><source src="/assets/media/{row["file"]}" type="video/mp4">{tracks}<a href="/assets/media/{row["file"]}">{cap}</a></video></noscript></div><figcaption>{cap}</figcaption></figure>'
hashes=[]
for lang in ('id','en'):
    en=lang=='en';pick=lambda a,b:b if en else a
    dst=out/('en/index.html' if en else 'index.html')
    page=html.document_fromstring(dst.read_text(encoding='utf-8'))
    head=page.find('head')
    title=pick('Dynanca — Enam aplikasi untuk belajar dan berkarya','Dynanca — Six apps for learning and creating')
    page.find('.//title').text=title
    for node in head.xpath('meta[@name="description" or @property="og:description"]'):node.set('content',meta[en])
    head.xpath('meta[@property="og:title"]')[0].set('content',title)
    linked=head.xpath('script[@type="application/ld+json"]')[0]
    data=json.loads(linked.text);data['description']=meta[en];linked.text=json.dumps(data,separators=(',',':'),ensure_ascii=False)
    hashes.append("'sha256-"+base64.b64encode(hashlib.sha256(linked.text.encode()).digest()).decode()+"'")
    head.append(parse(f'<link rel="stylesheet" href="{css}">'));head.append(parse(f'<script defer src="{js}"></script>'))
    for link in page.xpath('//a[@hreflang and @aria-label]'):
        link.set('aria-label', link.text.strip()+' — '+link.get('aria-label'))
    for card in page.find_class('product-card'):
        link=card.find_class('product-action')[0].find('a')
        if en: link.set('aria-label',link.text.strip()+' — '+card.find('div/h3').text_content())
    page.find_class('product-fact')[0].text=pick('27.040 soal akun premium - 200 soal akun free','27,040 questions for Premium accounts - 200 questions for Free accounts')
    # Preserve the identity, sequence and destination of the original cards.
    grid=page.find_class('product-grid')[0]; copies=[
      (pick('Dokumen','Documents'),pick('PaperForma · AI ke HTML/PDF','PaperForma · AI to HTML/PDF'),pick('Ubah tulisan dan hasil kerja AI menjadi dokumen HTML atau PDF yang siap ditinjau.','Turn AI-generated writing into HTML or PDF documents ready to review.'),'PF-S02'),
      (pick('Penulisan','Writing'),'Novel Helper',pick('Ruang kerja untuk mengembangkan ide cerita, menyusun bab, serta menjaga catatan penulisan.','A workspace for developing story ideas, organizing chapters and keeping writing notes.'),'NOV-S05'),
      (pick('Persiapan ujian','Exam preparation'),pick('Prediksi Soal PTN 2027','PTN 2027 Practice & Predictions'),pick('Latihan dan simulasi interaktif untuk persiapan PTN 2027.','Interactive practice and mock questions for 2027 university entrance preparation.'),'PTN-S04')]
    byid={x['id']:x for x in catalog}
    for group,content in zip(groups[3:],copies):
        _,slug,_,idname,enname,url,*_=group;category,name,description,pic=content;cid='product-'+slug
        thumb=image(byid[pic],lang,'(min-width:1200px) 380px, (min-width:768px) 45vw, 95vw')
        label=pick('Kunjungi produk','Visit product')
        grid.append(parse(f'<article id="{cid}" class="product-card" tabindex="-1" aria-labelledby="{cid}-title"><figure class="product-visual preview">{thumb}</figure><div class="product-content"><p class="category">{category}</p><h3 id="{cid}-title">{name}</h3><p class="product-description">{description}</p><div class="product-action"><a class="text-link" href="{url}" aria-label="{label} {name}">{label}</a><span class="external-note">{pick("Situs produk","Product website")}</span></div></div></article>'))
    hero=page.find_class('hero-intro')[0]
    hero.text=pick('Dynanca mengembangkan aplikasi untuk belajar, menulis, dan menyusun dokumen. Pilih kegiatan yang ingin Anda mulai.','Dynanca develops apps for learning, writing and preparing documents. Choose what you would like to do.')
    chooser=page.find_class('chooser')[0];chooser.find('h2').text=pick('Apa yang ingin Anda lakukan?','What would you like to do?')
    for g,t in zip(groups[3:],[pick('Menyusun dokumen','Prepare a document'),pick('Menulis novel','Write a novel'),pick('Berlatih untuk PTN','Prepare for the PTN')]):
        li=parse(etree.tostring(chooser.find('.//li'),encoding='unicode',method='html'));link=li.find('a');link.set('href','#product-'+g[1]);link.text=t;chooser.find('ul').append(li)
    grouphead=page.find_class('section-heading')[0];grouphead.find('h2').text=pick('Pilih aplikasi untuk kegiatan Anda.','Choose an app for what you want to do.')
    grouphead.xpath('p[last()]')[0].text=pick('Enam produk untuk belajar, berlatih, menulis, dan menyiapkan dokumen.','Six products for studying, practising, writing and preparing documents.')
    for nav in page.xpath('//nav[contains(@class,"desktop-nav") or contains(@class,"footer-nav") or ancestor::details[@id="mobile-menu"]]'):
        nav.insert(1,parse(f'<a href="#gallery">{pick("Galeri","Gallery")}</a>'));nav.append(parse(f'<a href="#contact">{pick("Kontak","Contact")}</a>'))
    index=''.join(f'<a href="#gallery-{g[0]}">{escape(g[4] if en else g[3])}</a>' for g in groups)
    gallery=parse(f'<section class="gallery-section" id="gallery" aria-labelledby="gallery-title" tabindex="-1"><div class="container"><div class="section-heading"><h2 id="gallery-title">{pick("Lihat aplikasinya bekerja.","See the apps in action.")}</h2><p>{pick("Jelajahi tampilan produk, perbesar gambar, atau putar demo singkat.","Browse product screens, enlarge an image or play a short demo.")}</p></div><nav class="gallery-index" aria-label="{pick("Galeri produk","Product galleries")}">{index}</nav></div></section>')
    for key,slug,_,nameid,nameen,url,desc,primary,secondary in groups:
        name=nameen if en else nameid;rows=[x for x in catalog if x['group']==key]
        leading=[byid[primary],byid[secondary]];rest=[x for x in rows if x['kind']=='image' and x not in leading];videos=[x for x in rows if x['kind']=='video']
        lead=''.join(shot(x,lang,'(max-width:539px) 92vw, (max-width:767px) 45vw, (min-width:1280px) 720px, 58vw') for x in leading)
        remaining=''.join(shot(x,lang,'(max-width:539px) 92vw, (max-width:767px) 48vw, 380px') for x in rest)
        films=''.join(film(x,lang) for x in videos)
        gallery[0].append(parse(f'<article class="story" id="gallery-{key}" data-product="{key}" tabindex="-1" aria-labelledby="story-{key}"><div class="story-heading"><div><h3 id="story-{key}">{name}</h3><p>{escape(desc[en])}</p></div><a class="text-link" href="{url}">{pick("Buka","Open")} {name}</a></div><div class="proof-pair">{lead}</div><h4 class="media-subtitle">{pick("Demo video","Video demos")}</h4><div class="films">{films}</div><details class="more-media"><summary>{pick("Lihat gambar lainnya","View more screenshots")} ({len(rest)})</summary><div class="shots">{remaining}</div></details></article>'))
    page.get_element_by_id('products').addnext(gallery)
    contact=parse(f'<section class="section container" id="contact" tabindex="-1" aria-labelledby="contact-title"><div class="section-heading"><h2 id="contact-title">{pick("Informasi transfer &amp; bantuan","Bank details &amp; support")}</h2><p>{pick("Periksa harga dan ketentuan di halaman produk pilihan Anda sebelum melakukan transfer.","Check the price and terms on your chosen product’s website before making a transfer.")}</p></div><div class="bank-grid"></div></section>')
    for i,(bank,owner,num,curr) in enumerate(methods):
        contact[1].append(parse(f'<article class="bank"><h3>{bank} · {curr}</h3><p>{owner}</p><span class="number" id="bank-{i}">{num}</span><button type="button" hidden data-copy="bank-{i}" data-owner="{owner}" aria-label="{pick("Salin nomor rekening","Copy number for")} {bank} {owner}">{pick("Salin nomor","Copy number")}</button></article>'))
    contact.append(parse('<p role="status" id="copy-status" aria-live="polite"></p>'))
    contact.append(parse('<h3>'+pick('Bantuan melalui WhatsApp','WhatsApp support')+'</h3>'))
    contact.append(parse('<div class="support-people"><a href="https://wa.me/628978197222" target="_blank" rel="noopener noreferrer"><strong>MURSOFI</strong> +62 897-8197-222</a><a href="https://wa.me/64223079076" target="_blank" rel="noopener noreferrer"><strong>MALVIN</strong> +64 22 307 9076</a></div>'))
    closing=page.find_class('closing-section')[0];closing.addprevious(contact);closing.xpath('.//p')[0].text=pick('Temukan aplikasi untuk topik belajar atau karya Anda berikutnya.','Find an app for your next subject or creative project.')
    # A text caption supplies the enlarged image description. Insert the actual img only upon opening.
    page.find('body').append(parse(f'<dialog id="gallery-view" aria-labelledby="view-title"><div class="lightbox-top"><h2 id="view-title">{pick("Tampilan produk","Product screenshot")}</h2><button type="button">{pick("Tutup","Close")}</button></div><div class="full-image"></div><p></p></dialog>'))
    dst.write_bytes(etree.tostring(page,method='html',encoding='utf-8',doctype='<!doctype html>'))
for file in [out/'_headers',out/'index.html',out/'en/index.html',out/'404.html',out/'en/404.html']:
    text=file.read_text(encoding='utf-8')
    # lxml retains literal apostrophes in metadata; untouched 404s use HTML entities.
    for old in ("img-src 'self';","img-src &#x27;self&#x27;;"):
        quote='&#x27;' if '&#' in old else "'"
        text=text.replace(old,old+' media-src '+quote+'self'+quote+';')
    if file.name=='_headers':text=text.replace("script-src 'self'","script-src 'self' "+' '.join(hashes))
    elif 'index' in file.name:text=text.replace("script-src 'self'","script-src 'self' "+' '.join(hashes))
    if file.name=='404.html':
        for code,name in [('ID','Bahasa Indonesia'),('EN','English')]:
            text=text.replace(f'aria-label="{name}"',f'aria-label="{code} — {name}"')
    file.write_bytes(text.encode('utf-8'))
# Remove superseded build outputs only if their names correctly identify their bytes.
for path in (out/'assets').glob('gallery-*'):
    if path.name not in {Path(css).name,Path(js).name} and path.is_file() and path.suffix in {'.css','.js'}:
        if path.stem == 'gallery-'+hashlib.sha256(path.read_bytes()).hexdigest()[:12]:
            path.unlink()
print(f'{len(groups)} products; {len(catalog)} original published scenes')
