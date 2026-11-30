# Blog con diseño editorial (pedido de Yinet, 28 nov 2026: "como el de David Roche, bien bonito").
# Se ejecuta después de sitio.py y vuelve a escribir blog.html y cada artículo con:
# título centrado, "En pocas palabras", índice numerado, barra de lectura, tablas limpias,
# preguntas frecuentes desplegables, caja final, autora y portada por bloques (1 grande + 2 chicas).
import re, html as H, json

ED_CSS = '''
/* ---------- blog editorial ---------- */
.ed-prog{position:fixed;left:0;top:0;height:3px;width:0;background:linear-gradient(90deg,#B5532B,#E8A27F);z-index:200;transition:width .1s linear}
.ed-top{background:#fff;padding:128px 20px 34px;text-align:center}
.ed-k{display:inline-block;font:600 12px/1.4 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#8C4A2F;margin:0 0 22px;text-decoration:none}
.ed-k:hover{color:#B5532B}
.ap .ed-top h1{font-family:"Inter Tight",sans-serif;font-weight:500;font-size:clamp(34px,5.2vw,62px);line-height:1.06;letter-spacing:-0.04em;max-width:18ch;margin:0 auto;color:var(--ink);text-wrap:balance}
.ap .ed-top .ed-sub{max-width:60ch;margin:22px auto 0 !important;font-size:clamp(17px,1.6vw,19px);line-height:1.55;color:var(--gray);font-style:italic;text-wrap:balance}
.ed-meta{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 22px;margin:22px 0 0;font:500 12px/1.4 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8a817a}
.ed-meta a{color:var(--ink);text-decoration:none;border-bottom:1px solid #E8A27F}
.ed-hero{max-width:1120px;margin:0 auto;padding:0 20px}
.ed-hero figure{margin:0}
.ed-hero img{display:block;width:100%;height:auto;max-height:640px;object-fit:cover;border-radius:22px}
.ed-hero figcaption{font-size:12.5px;color:#9a918a;text-align:right;margin-top:8px}
.ed-art{background:#fff;padding:46px 20px 90px}
.ed-w{max-width:700px;margin:0 auto;font-size:18.5px;line-height:1.72;color:#2b2b2e}
.ed-w>p,.ed-w .ed-body p{margin:0 0 20px;text-wrap:pretty}
.ed-resp{border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);padding:22px 0 24px;margin:0 0 36px}
.ed-resp b{display:block;font:600 12px/1.4 "JetBrains Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--ink);margin-bottom:10px}
.ed-resp p{margin:0 !important;font-size:17px;line-height:1.65;color:#4a4a4e}
.ed-ind{margin:0 0 46px}
.ed-ind>b{display:block;font:600 12px/1.4 "JetBrains Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--ink);margin-bottom:6px}
.ed-ind ol{list-style:none;margin:0;padding:0 !important;counter-reset:i !important;display:block !important}
.ed-ind li{counter-increment:i !important;border-bottom:1px solid var(--rule);padding:0 !important}
.ed-ind li::before{display:none !important}
.ed-w .ed-ind a{border:0;font-weight:400;display:flex;gap:16px;align-items:baseline;padding:11px 0;text-decoration:none;color:#2b2b2e !important;font-size:16px;line-height:1.4;transition:color .2s,padding .2s}
.ed-ind a::before{content:counter(i,decimal-leading-zero);font:500 11.5px "JetBrains Mono",monospace;color:#B5532B;flex:none;width:22px}
.ed-ind a:hover{color:#B5532B !important;padding-left:6px}
.ap .ed-w h2{font-family:"Inter Tight",sans-serif;font-weight:500;font-size:clamp(27px,3vw,36px);letter-spacing:-0.03em;line-height:1.15;margin:62px 0 18px;color:var(--ink);text-wrap:balance;scroll-margin-top:96px}
.ap .ed-w h3{font-family:"Inter Tight",sans-serif;font-size:clamp(20px,2vw,23px);font-weight:600;letter-spacing:-0.02em;line-height:1.3;margin:34px 0 10px;color:var(--ink);text-wrap:balance}
.ed-w b{color:var(--ink);font-weight:600}
.ed-w a{color:var(--ink);text-decoration:none;border-bottom:1px solid #E8A27F;font-weight:500}
.ed-w a:hover{color:#B5532B}
.ed-w ul,.ed-w ol{margin:0 0 24px;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}
.ed-w li{position:relative;padding-left:28px;max-width:none;text-wrap:pretty}
.ed-w ul li::before{content:"";position:absolute;left:4px;top:.68em;width:8px;height:8px;border-radius:50%;background:#B5532B}
.ed-w ol{counter-reset:n}
.ed-w ol li{counter-increment:n}
.ed-w ol li::before{content:counter(n);position:absolute;left:0;top:.18em;width:21px;height:21px;border-radius:50%;border:1px solid var(--ink);color:var(--ink);font:600 11.5px/19px "Inter Tight",sans-serif;text-align:center;box-sizing:border-box}
.ed-w blockquote{margin:40px 0;padding:6px 0 6px 26px;border-left:3px solid #B5532B;font-family:"Inter Tight",sans-serif;font-size:clamp(22px,2.4vw,27px);line-height:1.35;letter-spacing:-0.02em;color:var(--ink);text-wrap:balance}
.ed-w blockquote b{font-weight:600}
.ed-w .a-tab{border:0;border-radius:0;margin:26px 0 34px}
.ed-w .a-tab table{font-size:15.5px}
.ed-w .a-tab th{background:none;border-bottom:1px solid var(--ink);font:600 11.5px/1.4 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;padding:12px 14px 12px 0}
.ed-w .a-tab td{padding:14px 14px 14px 0;border-top:0;border-bottom:1px solid var(--rule)}
.ed-w .a-tab td:last-child{white-space:normal}
.ed-w figure.cap{margin:30px 0 36px}
.ed-rec{margin:0 0 30px;padding:20px;border-radius:22px;background:#141416;color:#fff;background-image:radial-gradient(110% 80% at 100% 0%,rgba(181,83,43,.5),transparent 60%)}
.ed-rec>b{display:block;font:600 11.5px/1.4 "JetBrains Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:#E8A27F;margin-bottom:14px}
.ed-rec>div{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.ed-w .ed-rec a{display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:16px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);color:#fff !important;text-decoration:none;font-size:15px;line-height:1.3;font-weight:500;transition:background .2s,transform .2s}
.ed-w .ed-rec a:hover{background:rgba(255,255,255,.14);transform:translateY(-2px)}
.ed-rec i{flex:none;width:38px;height:38px;border-radius:12px;display:grid;place-items:center;background:#E8A27F;color:#1D1D1F}
.ed-rec i svg,.ed-tag svg{width:20px;height:20px}
.ed-rec .rc-check i{background:#86EFAC}.ed-rec .rc-prompt i{background:#C4B5FD}.ed-rec .rc-quiz i{background:#FDE68A}.ed-rec .rc-pdf i,.ed-rec .rc-plant i{background:#93C5FD}
.ed-rec span{flex:1;min-width:0}
.ed-rec small{display:block;font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;color:rgba(255,255,255,.6);font-weight:600;margin-bottom:2px}
.ed-rec em{font-style:normal;color:#E8A27F;font-size:18px}
.ed-tag{display:inline-flex;align-items:center;gap:5px;margin-left:8px;padding:3px 9px 3px 7px;border-radius:999px;font:600 11px/1.3 "Inter",sans-serif;font-style:normal;white-space:nowrap;background:#FBF2EC;color:#B5532B;vertical-align:middle}
.ed-tag svg{width:13px;height:13px}
.ed-tag.rc-check{background:#DCF5E6;color:#15803D}.ed-tag.rc-prompt{background:#EDE9FE;color:#6D28D9}.ed-tag.rc-quiz{background:#FEF3C7;color:#B45309}.ed-tag.rc-pdf,.ed-tag.rc-plant{background:#DBEAFE;color:#1D4ED8}
.ed-tag{margin-top:2px}
[id^="herramienta-"]{scroll-margin-top:90px}
@media(max-width:620px){.ed-rec{padding:16px}.ed-rec>div{grid-template-columns:1fr}}

.ed-body{counter-reset:sec}
.ap .ed-body>h2{counter-increment:sec}
.ap .ed-body>h2::before{content:counter(sec,decimal-leading-zero);display:block;width:max-content;font:600 12px/1 "JetBrains Mono",monospace;letter-spacing:.08em;color:#B5532B;background:#FBF2EC;border:1px solid #F0D9CB;padding:6px 9px;border-radius:999px;margin-bottom:14px}
.ap .ed-body>h2[data-s=mal]::before{color:#C2410C;background:#FFF1EC;border-color:#FBCFBF}
.ap .ed-body>h2[data-s=bien]::before{color:#15803D;background:#ECFDF3;border-color:#BBF0CF}
.ed-resp{border:0 !important;border-radius:22px;padding:24px 26px 26px !important;background:linear-gradient(135deg,#FBF2EC,#FFF8F3);box-shadow:inset 0 0 0 1px #F0D9CB}
.ed-resp b{display:flex !important;align-items:center;gap:8px;color:#B5532B !important}
.ed-resp b::before{content:"";width:16px;height:16px;background:#B5532B;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linejoin='round'%3E%3Cpath d='M13 2 3 14h9l-1 8 10-12h-9l1-8z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linejoin='round'%3E%3Cpath d='M13 2 3 14h9l-1 8 10-12h-9l1-8z'/%3E%3C/svg%3E") center/contain no-repeat}
.ed-w blockquote{background:#FBF2EC;border-radius:0 18px 18px 0;padding:22px 26px !important}
.ed-w .a-tab thead th,.ed-w .a-tab tr:first-child th{color:#B5532B !important;border-bottom:2px solid #B5532B !important}
.ed-w .a-tab tbody tr:nth-child(even){background:#FCF8F5}
.ed-w ul.ed-mal li::before,.ed-w ol.ed-mal li::before,.ed-w ul.ed-bien li::before,.ed-w ol.ed-bien li::before,.ed-vs li::before{content:"" !important;position:absolute;left:0 !important;top:.2em !important;width:22px !important;height:22px !important;border-radius:50% !important;border:0 !important;background-repeat:no-repeat;background-position:center;background-size:13px}
.ed-w .ed-mal li,.ed-w .ed-bien li,.ed-vs li{padding-left:34px !important}
.ed-w .ed-mal li::before,.ed-vs-no li::before{background-color:#FDE7E1 !important;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23C2410C' stroke-width='3.2' stroke-linecap='round'%3E%3Cpath d='M18 6 6 18M6 6l12 12'/%3E%3C/svg%3E") !important}
.ed-w .ed-bien li::before,.ed-vs-si li::before{background-color:#DCF5E6 !important;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2315803D' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 6 9 17l-5-5'/%3E%3C/svg%3E") !important}
.ed-w ul.ed-mal,.ed-w ol.ed-mal{background:#FFF7F4;border:1px solid #FBDDD2;border-radius:20px;padding:20px 20px 20px 18px !important;gap:14px !important}
.ed-w ul.ed-bien,.ed-w ol.ed-bien{background:#F3FCF6;border:1px solid #CDEFD9;border-radius:20px;padding:20px 20px 20px 18px !important;gap:14px !important}
.ed-vs{margin:48px 0;padding:0}
.ap .ed-w .ed-vs-t{font-family:"Inter Tight",sans-serif;font-weight:600;font-size:clamp(22px,2.4vw,26px);letter-spacing:-.025em;color:var(--ink);margin:0 0 14px}
.ed-vs-g{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ed-vs-g>div{border-radius:20px;padding:20px 20px 8px}
.ed-vs-no{background:#FFF7F4;border:1px solid #FBDDD2}
.ed-vs-si{background:#F3FCF6;border:1px solid #CDEFD9}
.ed-vs-g b{display:inline-block;font:600 12px/1 "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;padding:7px 10px;border-radius:999px;margin-bottom:14px}
.ed-vs-no b{color:#C2410C;background:#FDE7E1}
.ed-vs-si b{color:#15803D;background:#DCF5E6}
.ed-w .ed-vs ul{gap:12px !important;font-size:16px;line-height:1.5}
@media(max-width:620px){.ed-vs-g{grid-template-columns:1fr}}

.ed-ind{border:1px solid var(--rule);border-radius:16px;padding:0 18px}
.ed-ind summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:15px 0}
.ed-ind summary::-webkit-details-marker{display:none}
.ed-ind summary b{margin:0 !important}
.ed-ind summary span{font-size:13.5px;color:#9a918a}
.ed-ind[open] summary span{visibility:hidden}
.ed-ind ol{padding-bottom:10px !important}
.ed-ind li:last-child{border-bottom:0}
.ed-ban{position:relative;margin:56px 0;padding:34px 30px 30px;border-radius:24px;color:#fff;overflow:hidden;background:#141416;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px),radial-gradient(120% 90% at 100% 0%,rgba(181,83,43,.55),transparent 60%);background-size:28px 28px,28px 28px,auto}
.ed-ban small{display:block;font:600 11.5px/1.4 "JetBrains Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#E8A27F;margin-bottom:12px}
.ap .ed-w .ed-ban p{color:rgba(255,255,255,.78);font-size:16.5px;line-height:1.55;margin:0 0 18px;max-width:52ch}
.ap .ed-w .ed-ban .ed-ban-t,.ap .ed-w .ed-ban2 .ed-ban-t{font-family:"Inter Tight",sans-serif;font-weight:600;font-size:clamp(24px,3vw,31px);line-height:1.15;letter-spacing:-.03em;color:#fff;margin:0 0 12px;text-wrap:balance}
.ed-w .ed-ban-n{display:grid !important;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px !important;margin:0 0 22px !important}
.ed-w .ed-ban-n li{padding:12px 14px !important;border:1px solid rgba(255,255,255,.14);border-radius:14px;font-size:12.5px;line-height:1.3;color:rgba(255,255,255,.7)}
.ed-w .ed-ban-n li::before{display:none}
.ed-w .ed-ban-n b{display:block;color:#E8A27F;font:600 22px/1.1 "Inter Tight",sans-serif;letter-spacing:-.03em;margin-bottom:4px}
.ed-ban-b{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px}
.ed-w .ed-ban .lnk{color:#fff;border-bottom:1px solid rgba(255,255,255,.4);font-size:15px}
.ap .ed-w .ed-ban .btn{border-bottom:0;background:#E8A27F;color:#1D1D1F !important}.ap .ed-w .ed-ban .btn:hover{background:#fff}.ap .ed-w .ed-ban2 .btn{border-bottom:0;background:#1D1D1F;color:#fff !important}
.ed-w .ed-ban2 ul.ed-bien{background:#fff}
.ed-w .ed-ban-n b{white-space:nowrap}
.ed-ban2{margin:56px 0;padding:30px;border-radius:24px;background:#FBF2EC;border:1px solid #F0D9CB}
.ap .ed-w .ed-ban2 .ed-ban-t{color:var(--ink)}
.ed-ban2>p{margin:0 0 10px !important;font-size:16.5px}
.ed-ban2 ul{margin:0 0 22px !important}
@media(max-width:620px){.ed-ban,.ed-ban2{padding:26px 20px;margin:44px 0}.ed-w .ed-ban-n{gap:8px !important}.ed-w .ed-ban-n li{padding:10px !important;font-size:11.5px}.ed-w .ed-ban-n b{font-size:15.5px}}

.ed-w figure.cap a{display:block;border:1px solid #E8DED7;border-radius:14px;overflow:hidden;box-shadow:0 18px 40px -24px rgba(60,30,15,.35);background:#fff;border-bottom:1px solid #E8DED7}
.ed-w figure.cap img{display:block;width:100%;height:auto}
.ed-w figure.cap figcaption{font-size:13.5px;line-height:1.5;color:#6b625d;margin-top:10px;padding-left:12px;border-left:2px solid #B5532B}
.ed-w .a-tab tr{transition:background .2s}
.ed-w .a-tab tbody tr:hover{background:#FBF2EC}
.ed-w .a-num{gap:0;border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);margin:30px 0 34px}
.ed-w .a-num div{animation:none !important;opacity:1 !important;border:0;border-radius:0;padding:20px 18px 20px 0;background:none}
.ed-w .a-num div+div{border-left:1px solid var(--rule);padding-left:18px}
.ed-w .a-num b{font-weight:500;color:#B5532B;font-size:clamp(30px,3.4vw,40px)}
.ed-caso{margin:36px 0;padding:28px 28px 26px;border-radius:22px;background:#14110F;color:#E9E4DF;position:relative;overflow:hidden}
.ed-caso::after{content:"";position:absolute;right:-60px;top:-60px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle,#B5532B55,transparent 70%)}
.ed-caso small{display:block;font:600 11.5px/1.4 "JetBrains Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:#E8A27F;margin-bottom:12px}
.ap .ed-caso h3{color:#fff;margin:0 0 10px}
.ed-caso p{color:rgba(233,228,223,.82) !important;font-size:16.5px;line-height:1.6;margin:0 0 12px !important}
.ed-caso ul{margin:6px 0 4px}
.ed-caso li{font-size:16px;color:rgba(233,228,223,.9)}
.ed-caso li::before{background:#E8A27F !important}
.ed-caso b{color:#fff !important}
.ed-caso a{color:#E8A27F !important;border-color:#E8A27F55 !important}
.ed-faq{margin:64px 0 0}
.ed-faq details{border-bottom:1px solid var(--rule)}
.ed-faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:18px;padding:20px 2px;font:500 17.5px/1.4 "Inter",sans-serif;color:var(--ink)}
.ed-faq summary::-webkit-details-marker{display:none}
.ed-faq summary i{flex:none;font-style:normal;font-size:22px;color:#B5532B;transition:rotate .3s}
.ed-faq details[open] summary i{rotate:45deg}
.ed-faq details>div{padding:0 2px 20px;font-size:16.5px;line-height:1.65;color:#4a4a4e}
.ed-faq details>div p{margin:0 0 10px !important}
.ed-pilar{margin:56px 0 0;padding:30px;border-radius:26px;color:#fff;background:#4A1F0E;background-image:radial-gradient(110% 90% at 0% 0%,#E8A27F 0%,rgba(181,83,43,.9) 40%,transparent 78%),radial-gradient(80% 70% at 100% 100%,rgba(232,162,127,.35),transparent 70%);box-shadow:0 18px 40px rgba(90,40,20,.22)}
.ed-pw{display:flex;align-items:center;gap:16px}
.ed-pw img{width:64px;height:64px;border-radius:50%;object-fit:cover;object-position:50% 22%;border:2px solid rgba(255,255,255,.85);flex:none}
.ed-pilar small{display:block;font:600 11.5px/1.4 "JetBrains Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.85);margin-bottom:4px}
.ed-pilar .ed-pt{font-size:clamp(22px,2.6vw,28px) !important;line-height:1.15 !important;font-weight:600;letter-spacing:-.015em;margin:0 !important;color:#fff}
.ed-pok{display:flex !important;flex-direction:row !important;flex-wrap:wrap;gap:8px !important;margin:20px 0 22px !important}
.ed-pok li{display:inline-flex !important;align-items:center;gap:8px;margin:0 !important;padding:7px 13px 7px 9px !important;border-radius:99px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.22);font-size:14px;color:#fff}
.ed-pok li::before{content:"" !important;position:static !important;display:block !important;width:18px;height:18px;border-radius:50%;background:rgba(255,255,255,.2) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/11px no-repeat !important}
.ed-pb{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}
.ed-pilar .btn{font-size:15px;background:#fff !important;color:#2A140B !important;border-color:#fff !important}
.ed-pilar .lnk{font-size:15px;color:#fff !important;border-color:rgba(255,255,255,.6) !important}
.ed-autor{display:flex;gap:22px;align-items:flex-start;margin:40px 0 0;padding:26px;border:1px solid var(--rule);border-radius:18px;background:#fbf7f4}
.ed-autor img{width:84px;height:84px;border-radius:50%;object-fit:cover;object-position:50% 22%;flex:none}
.ed-autor small{display:block;font:500 11px/1.4 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#a0623f}
.ed-autor>div>b{display:block;font-size:18px;color:var(--ink);margin:2px 0 6px}
.ed-autor p{margin:0 0 10px !important;font-size:15px !important;line-height:1.55;color:var(--gray)}
.ed-cred{display:flex !important;flex-direction:row !important;flex-wrap:wrap;gap:8px;list-style:none;margin:4px 0 12px !important;padding:0 !important}
.ed-cred li{display:inline-block !important;margin:0 !important;padding:5px 12px;border-radius:99px;background:#fff;border:1px solid #ecd9cc;font-size:13px;color:var(--ink)}
.ed-cred li::before{display:none !important}.ed-cred b{display:inline;font-size:13px;color:#a0623f}
.ed-met{font-size:14px !important}.ed-met b{display:inline;font-size:14px}
.ed-red{display:flex;flex-wrap:wrap;gap:16px;font-size:14px !important;margin:0 !important}
.ed-fue{margin:44px 0 0}.ed-fue h2{font-size:22px !important;margin:0 0 8px !important}.ed-fue h2::before{display:none !important}
.ed-fue>p{font-size:14px !important;color:var(--gray)}
.ed-fue ol{margin:10px 0 0 !important;padding-left:22px !important;font-size:14px;line-height:1.5}
.ed-fue li{margin:0 0 6px !important}.ed-fue a{color:var(--ink);text-decoration:underline;text-decoration-color:#d9b9a5;text-underline-offset:3px;word-break:break-word}
@media(max-width:600px){.ed-autor{flex-direction:column;gap:14px;padding:20px}}
.ed-rel{background:#FCF8F5;padding:80px 20px}
.ed-rel-w{max-width:1120px;margin:0 auto}
.ap .ed-rel h2{font-family:"Inter Tight",sans-serif;font-weight:500;font-size:clamp(30px,3.6vw,46px);letter-spacing:-0.035em;margin:0 0 30px}
/* portada del blog */
.eb-top{background:#fff;padding:128px 20px 30px;text-align:center}
.ap .eb-top h1{font-family:"Inter Tight",sans-serif;font-weight:400;font-size:clamp(40px,6vw,78px);letter-spacing:-0.045em;line-height:1.02;margin:0}
.eb-top h1 em{font-style:italic;font-weight:500;color:#B5532B}.eb-top h1 .nw{white-space:nowrap}
.eb-top p{max-width:56ch;margin:20px auto 0;font-size:17.5px;line-height:1.6;color:var(--gray);font-style:italic}
.eb-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;max-width:980px;margin:30px auto 0;padding:0 20px}
.eb-chips button{font:500 12px/1 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--rule);background:#fff;border-radius:999px;padding:12px 18px;cursor:pointer;color:var(--ink);transition:background .25s,color .25s,border-color .25s}
.eb-chips button sup{font-size:9.5px;margin-left:3px;color:#B5532B}
.eb-chips button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.eb-chips button[aria-pressed=true] sup{color:#E8A27F}
.eb{max-width:1160px;margin:0 auto;padding:40px 20px 90px}
.eb-dest{display:grid;grid-template-columns:1.25fr 1fr;gap:42px;align-items:center;text-decoration:none;color:inherit;padding:0 0 46px;border-bottom:1px solid var(--ink);margin-bottom:46px}
.eb-f{overflow:hidden;border-radius:20px;background:#F4E6DD;aspect-ratio:3/2}
.eb-f img{width:100%;height:100%;object-fit:cover;display:block;transition:scale .8s cubic-bezier(.2,.7,.2,1)}
a:hover .eb-f img{scale:1.035}
.eb-k{display:block;font:600 11.5px/1.4 "JetBrains Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:#8C4A2F;margin:0 0 12px}
.ap .eb-dest h2{font-family:"Inter Tight",sans-serif;font-weight:500;font-size:clamp(30px,3.6vw,46px);letter-spacing:-0.035em;line-height:1.08;margin:0 0 16px;text-wrap:balance}
.eb-dest p{font-size:17px;line-height:1.6;color:var(--gray);margin:0 0 18px}
.eb-ir{font:600 12px/1 "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--ink)}
.eb-ir i{font-style:normal;display:inline-block;transition:translate .3s}
a:hover .eb-ir i{translate:5px 0}
.eb>.eb-blq:nth-last-child(2),.eb>.eb-fin{border-bottom:0;margin-bottom:0;padding-bottom:0}
.eb-blq{display:grid;grid-template-columns:1.35fr 1fr;gap:40px;padding:0 0 46px;margin:0 0 46px;border-bottom:1px solid var(--rule)}
.eb-blq.der{grid-template-columns:1fr 1.35fr}
.eb-blq.der .eb-may{order:2}
.eb-may,.eb-men{text-decoration:none;color:inherit;display:block}
.ap .eb-may h3{font-family:"Inter Tight",sans-serif;font-weight:500;font-size:clamp(24px,2.6vw,32px);letter-spacing:-0.03em;line-height:1.15;margin:18px 0 10px;text-wrap:balance}
.eb-may p{font-size:16px;line-height:1.55;color:var(--gray);margin:0 0 14px}
.eb-mens{display:flex;flex-direction:column;gap:26px}
.eb-men{display:grid;grid-template-columns:150px 1fr;gap:18px;align-items:start}
.eb-men .eb-f{border-radius:14px}
.ap .eb-men h3{font-family:"Inter Tight",sans-serif;font-weight:500;font-size:19px;letter-spacing:-0.02em;line-height:1.25;margin:0 0 8px;text-wrap:balance}
.eb-men p{font-size:14.5px;line-height:1.5;color:var(--gray);margin:0;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.eb-men .eb-k{margin-bottom:6px;font-size:10.5px}
.eb-lista{display:none;grid-template-columns:repeat(3,minmax(0,1fr));gap:34px 26px}
.eb-lista .eb-may h3{font-size:21px}
.eb.filtrado .eb-dest,.eb.filtrado .eb-blq{display:none}
.eb.filtrado .eb-lista{display:grid}
@media (max-width:860px){
.eb-dest,.eb-blq,.eb-blq.der{grid-template-columns:minmax(0,1fr);gap:22px}
.eb-blq.der .eb-may{order:0}
.eb-lista{grid-template-columns:minmax(0,1fr)}
.eb-men{grid-template-columns:110px 1fr}
.ed-top,.eb-top{padding-top:108px}
.ed-w{font-size:17.5px}
.ed-caso{padding:22px 20px}.ed-pilar{padding:24px 20px}
.ed-w .a-num div+div{border-left:0;border-top:1px solid var(--rule);padding-left:0}
}
'''

ED_JS = '''<script>(function(){var b=document.querySelector(".ed-prog"),a=document.querySelector(".ed-art");if(b&&a)addEventListener("scroll",function(){var r=a.getBoundingClientRect(),h=r.height-innerHeight;b.style.width=Math.max(0,Math.min(100,-r.top/h*100))+"%"},{passive:true})})();</script>'''

def _slug_h(t):
    t = re.sub(r'<[^>]+>', '', t).lower()
    for a, b in (('á', 'a'), ('é', 'e'), ('í', 'i'), ('ó', 'o'), ('ú', 'u'), ('ñ', 'n'), ('ü', 'u')): t = t.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60]

def _caso(bloque):
    # !caso Etiqueta|Título  + líneas siguientes hasta "!fin"
    cab, cuerpo = bloque.split('\n', 1)
    et, ti = (cab.split('|') + [''])[:2]
    return f'<div class="ed-caso"><small>{et}</small><h3>{inl(ti)}</h3>{md(cuerpo)}</div>'

_VS = []
def _vs(m):
    tit, cuerpo = m.group(1), m.group(2)
    mal = [l[2:] for l in cuerpo.split('\n') if l.startswith('x ')]
    bien = [l[2:] for l in cuerpo.split('\n') if l.startswith('v ')]
    li = lambda xs: ''.join(f'<li>{inl(x)}</li>' for x in xs)
    return ('\n<div class="ed-vs"><p class="ed-vs-t">' + inl(tit) + '</p><div class="ed-vs-g">'
            f'<div class="ed-vs-no"><b>Así no</b><ul>{li(mal)}</ul></div><div class="ed-vs-si"><b>Así sí</b><ul>{li(bien)}</ul></div></div></div>\n')

def md_ed(body):
    body = re.sub(r'^!vs (.*?)\n(.*?)^!fin\s*$', lambda m: '!!HTML' + str(len(_VS) - 1) + '!!\n' if _VS.append(_vs(m)) is None else '', body, flags=re.S | re.M)
    # casos prácticos (bloques)
    partes = re.split(r'^!caso (.*?)\n(.*?)^!fin\s*$', body, flags=re.S | re.M)
    out = []
    for i, p in enumerate(partes):
        if i % 3 == 0: out.append(md(p) if p.strip() else '')
        elif i % 3 == 1: cab = p
        else: out.append(_caso(cab + '\n' + p))
    h = '\n'.join(out)
    for i, v in enumerate(_VS): h = re.sub(r'(<p>)?!!HTML' + str(i) + r'!!(</p>)?', lambda _: v, h)
    _VS.clear()
    idx = []
    def _h2(m):
        t = m.group(1); s = _slug_h(t)
        idx.append((s, t)); return f'<h2 id="{s}">{t}</h2>'
    h = re.sub(r'<h2>(.*?)</h2>', _h2, h)
    return h, idx

def faq_de(body):
    if '\n## Preguntas frecuentes' not in '\n' + body: return body, []
    k = ('\n' + body).index('\n## Preguntas frecuentes')
    pre, faq = body[:max(0, k - 1)], ('\n' + body)[k:]
    qs = re.findall(r'^### (.+?)\n(.*?)(?=^### |\Z)', faq, flags=re.S | re.M)
    return pre, [(q.strip(), a.strip()) for q, a in qs]

GANCHO = {'ia-aplicada': '¿Quieres que la IA trabaje en tu negocio este mes, no dentro de un año?',
  'herramientas': '¿Quieres estas cuentas hechas con los números reales de tu negocio?',
  'google-ads': '¿Tu publicidad en Google vende o solo gasta?',
  'meta-ads': '¿Tus anuncios en Facebook e Instagram traen clientes o solo likes?',
  'estrategias': '¿Cuántas ventas se te quedan en el camino cada mes?',
  'marketing-b2b': '¿Tu marketing te trae reuniones con clientes que sí compran?',
  'analisis-de-casos': '¿Quieres un caso así en tu negocio?'}

MAL_RE = re.compile(r'error|evit|riesg|trampa|cuidado|no hag|equivoc|qué no|lo que no|señales de alerta|mitos', re.I)
BIEN_RE = re.compile(r'qué sí|sí funciona|buenas prácticas|debe incluir|claves|cómo evitar|checklist|lista de revisión|ventajas|beneficios', re.I)
AVISO = ('Atención', 'Importante', 'Ojo', 'Cuidado', 'Aviso', 'Advertencia')
TIP = ('Regla de oro', 'Consejo', 'Tip', 'Truco', 'Dato', 'Clave')

def semaforo(h):
    partes = re.split(r'(<h[23][^>]*>.*?</h[23]>)', h, flags=re.S)
    modo2 = modo = ''
    for i, p in enumerate(partes):
        m = re.match(r'<h([23])[^>]*>(.*?)</h[23]>', p, flags=re.S)
        if m:
            t = re.sub(r'<[^>]+>', '', m.group(2))
            mm = 'mal' if MAL_RE.search(t) else 'bien' if BIEN_RE.search(t) else ''
            if m.group(1) == '2': modo2 = modo = mm
            else: modo = mm or modo2
            if mm: partes[i] = p.replace('<h' + m.group(1), f'<h{m.group(1)} data-s="{mm}"', 1)
            continue
        if modo:
            p = re.sub(r'<(ul|ol)>', lambda x: f'<{x.group(1)} class="ed-{modo}">', p)
        def _call(x):
            et = x.group(1).rstrip(':.').strip()
            k = 'aviso' if et in AVISO else 'tip' if et in TIP else ''
            return f'<p class="ed-{k}">' if k else x.group(0)
        p = re.sub(r'<p>(?=<b>([^<]{2,20})</b>)', lambda x: _call(x), p)
        partes[i] = p
    return ''.join(partes)

_ICO = {'calc': '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M16 14v4M16 10h.01M12 10h.01M8 10h.01M12 14h.01M8 14h.01M12 18h.01M8 18h.01"/>',
  'check': '<path d="m3 17 2 2 4-4M3 7l2 2 4-4M13 6h8M13 12h8M13 18h8"/>',
  'prompt': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M13 8H7M17 12H7"/>',
  'pdf': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M12 18v-6M9 15l3 3 3-3"/>',
  'quiz': '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
  'plant': '<path d="M12.5 22H18a2 2 0 0 0 2-2V7l-5-5H6a2 2 0 0 0-2 2v9.5"/><path d="M14 2v4a2 2 0 0 0 2 2h4M13.4 15.6a1 1 0 1 0-3-3l-5 5a2 2 0 0 0-.5.9l-.8 2.8a.5.5 0 0 0 .6.6l2.9-.8a2 2 0 0 0 .8-.5z"/>'}
_TIPO = {'calc': 'Calculadora', 'check': 'Lista interactiva', 'prompt': 'Instrucciones para copiar', 'pdf': 'Plantilla en PDF', 'quiz': 'Test rápido', 'plant': 'Plantilla para llenar'}
def _svg(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_ICO[k]}</svg>'

def recursos(h):
    rec = []; n = [0]; vistos = set()
    pat = re.compile(r'<iframe [^>]*title="([^"]+)"[^>]*>|<div class="wg([^"]*)"([^>]*)>(?:<p class="wg-t">[^<]*</p>)?(?:<h3>(.*?)</h3>)?|<div class="a-dl"><p>(.*?)</p><a class="btn btn-a"[^>]*>(.*?)</a>', re.S)
    def _m(m):
        t0 = m.group(0)
        if m.group(1): k, tit = ('pdf', 'Arma tu contrato con influencers y descárgalo en PDF') if 'ontrato' in m.group(1) else ('calc', m.group(1))
        elif m.group(6) is not None: k, tit = 'pdf', re.sub(r'<[^>]+>', '', m.group(6))
        else:
            cls, at, h3 = m.group(2), m.group(3), re.sub(r'<[^>]+>', '', m.group(4) or '')
            if 'data-calc' in at or 'wg-crm' in cls: k = 'calc'
            elif 'data-quiz' in at: k = 'quiz'
            elif 'data-lista' in at: k = 'check'
            elif 'wg-pms' in cls: k = 'prompt'
            elif 'data-arma' in at or 'data-plantilla' in at: k = 'plant'
            else: return t0
            tit = h3 or _TIPO[k]
        if k == 'prompt':
            if 'prompt' in vistos: return t0
            tit = 'Instrucciones listas para copiar y pegar en Claude'
        vistos.add(k); n[0] += 1; rid = f'herramienta-{n[0]}'
        rec.append((rid, k, tit, m.start()))
        return re.sub(r'^<(iframe|div)', lambda x: f'<{x.group(1)} id="{rid}"', t0, 1)
    h = pat.sub(_m, h)
    # sección (h2) de cada recurso
    h2s = [(m.start(), m.group(1)) for m in re.finditer(r'<h2 id="([^"]+)"', h)]
    por_sec = {}
    for rid, k, tit, _ in rec:
        p = h.find(f'id="{rid}"'); sec = None
        for pos, sid in h2s:
            if pos < p: sec = sid
        if sec: por_sec.setdefault(sec, [])
        if sec and k not in por_sec[sec]: por_sec[sec].append(k)
    return h, rec, por_sec

def caja_recursos(rec):
    if not rec: return ''
    it = ''.join(f'<a href="#{rid}" class="rc-{k}"><i>{_svg(k)}</i><span><small>{_TIPO[k]}</small>{tit}</span><em aria-hidden="true">↓</em></a>' for rid, k, tit, _ in rec)
    return f'<nav class="ed-rec" aria-label="Herramientas de esta guía"><b>Úsalo mientras lees · {len(rec)} herramienta{"s" if len(rec) > 1 else ""} gratis</b><div>{it}</div></nav>'

def banner_a(c0, href, nom):
    return (f'<aside class="ed-ban"><small>Sin ventas no hay negocio</small><p class="ed-ban-t">{GANCHO.get(c0, GANCHO["estrategias"])}</p>'
            f'<p>Reviso tu caso y te digo qué haría yo con tus números, tu ciudad y tu presupuesto. Respuesta en 48 horas.</p>'
            f'<ul class="ed-ban-n"><li><b>hasta 12,3x</b>retorno en negocios que acompaño</li><li><b>6</b>países</li><li><b>+10</b>años vendiendo</li></ul>'
            f'<div class="ed-ban-b"><a href="#solicitud" class="btn btn-a">Solicitar diagnóstico</a><a class="lnk" href="{href}">Ver {nom}</a></div></aside>')

def banner_b():
    return ('<aside class="ed-ban2"><p class="ed-ban-t">Esto, aplicado a tu negocio.</p><p>En un diagnóstico revisamos contigo:</p>'
            '<ul class="ed-bien"><li>Cuánto te cuesta hoy cada cliente</li><li>En qué paso se pierden tus ventas</li><li>Qué conviene automatizar primero</li></ul>'
            '<a href="#solicitud" class="btn btn-a">Quiero mi diagnóstico</a></aside>')

def partir_parrafos(h):
    def _p(m):
        t = m.group(1)
        if len(re.sub(r'<[^>]+>', '', t).split()) < 70: return m.group(0)
        cortes = [x.end() for x in re.finditer(r'(?<=[a-záéíóúñ0-9\)”"%])\. (?=[A-ZÁÉÍÓÚÑ¿¡])', t)]
        cortes = [c for c in cortes if t[:c].count('<') == t[:c].count('>') and not re.search(r'<(b|a|em|i|strong)[^>]*>[^<]*$', t[:c])]
        if not cortes: return m.group(0)
        mid = min(cortes, key=lambda c: abs(c - len(t) / 2))
        return f'<p>{t[:mid].rstrip()}</p><p>{t[mid:].lstrip()}</p>'
    return re.sub(r'<p>(.*?)</p>', _p, h, flags=re.S)

def con_banners(h, c0, href, nom):
    pos = [m.start() for m in re.finditer(r'<h2 id=', h)]
    if len(pos) < 4: return h
    i1, i2 = pos[round(len(pos) * .33)], pos[round(len(pos) * .7)]
    return h[:i1] + banner_a(c0, href, nom) + h[i1:i2] + banner_b() + h[i2:]

AUTORA = ('<div class="ed-autor"><img src="img/yinet-retrato.jpg" alt="Yinet Jiménez, consultora en ventas y marketing" width="76" height="76" decoding="async">'
  '<div><small>Escrito y revisado por</small><b>Yinet Jiménez</b><p>Consultora integral en ventas y CEO de Scala Consultorías. Empecé en marketing con SEO en la universidad y llevo más de 10 años '
  'ordenando publicidad, ventas y números de negocios en 6 países. Estudié Lingüística aplicada al marketing en la Universidad Central Marta Abreu de Las Villas '
  'y tengo la Certificación IAN de la Universidad de Vilma Núñez.</p>'
  '<ul class="ed-cred"><li><b>+10</b> años</li><li><b>6</b> países</li><li>hasta <b>12,3x</b> de retorno</li></ul>'
  '<p class="ed-met"><b>Cómo hago estas guías:</b> pruebo cada herramienta con capturas reales, reviso cada dato en su fuente oficial y uso lo que veo en los negocios que acompaño.</p>'
  '<p class="ed-red"><a href="quien-es-yinet-jimenez.html">Conóceme</a><a href="https://www.linkedin.com/in/yinetjimenezconsultora" rel="noopener" target="_blank">LinkedIn</a><a href="https://www.instagram.com/yinetjimenezh" rel="noopener" target="_blank">Instagram</a></p></div></div>')
REVISADO = ('2026-11-28', '28 de noviembre de 2026')
def fuentes_h(slug):
    import os
    p = next((q for q in ('../sitio/fuentes/' + slug + '.txt', 'sitio/fuentes/' + slug + '.txt', 'fuentes/' + slug + '.txt') if os.path.exists(q)), None)
    if not p: return ''
    fs = [l.strip().rsplit('|', 1) for l in open(p) if '|' in l]
    if not fs: return ''
    li = ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{l}</a></li>' for l, u in fs)
    return (f'<section class="ed-fue" id="fuentes"><h2>Fuentes consultadas</h2><p>Revisé cada dato en su fuente el {REVISADO[1]}. '
            f'Los precios y las reglas cambian: vuelvo a revisar esta guía cada vez que una plataforma los actualiza.</p><ol>{li}</ol></section>')

_CIU = re.compile(r'celaya|leon|queretaro|salamanca|irapuato|salvatierra|aguascalientes|san-miguel|san-juan|bajio|guanajuato', re.I)
_STOP = set('para como cuanto cuesta tu tus que con del los las una por sin mas qué cómo cuánto guía 2026 en de la el y a mi un es al'.split())
def _pal(x): return {w for w in re.findall(r'[a-záéíóúñ]{4,}', (x['TITULO'] + ' ' + x['DESC']).lower())} - _STOP
def _afin(a, b):
    sc = 3 * len(set(cats(a)) & set(cats(b))) + len(_pal(a) & _pal(b))
    if _CIU.search(b['slug']) and not _CIU.search(a['slug']): sc -= 6
    return sc


_AUTO = [('Gallo Travel','portafolio-gallo-travel.html'),('Eventia','portafolio-eventia.html'),('embudo de ventas','embudo-de-ventas.html'),('proceso de ventas','proceso-de-ventas.html'),
 ('plan de marketing','plan-de-marketing.html'),('Perfil de Negocio','como-publicar-mi-negocio-en-google.html'),('ROAS','cuanto-vender-para-que-la-publicidad-sea-rentable.html'),
 ('Google Ads','experta-google-ads.html'),('Meta Ads','experta-meta-ads.html'),('Kommo','cuanto-cuesta-un-crm.html'),('CRM','cuanto-cuesta-un-crm.html'),
 ('agentes de IA','agentes-de-ia-para-empresas.html'),('página web','cuanto-cuesta-una-pagina-web.html'),('tienda online','cuanto-cuesta-una-tienda-online.html'),
 ('Claude','que-es-claude-para-empresas.html'),('calcular el precio','como-calcular-el-precio-de-un-servicio.html')]
def autoenlaces(h, slug):
    w = len(re.sub(r'<[^>]+>', ' ', h).split())
    falta = min(6, max(0, -(-3 * w // 1000) - len(re.findall(r'href="(?!https?:|#)[a-z0-9-]+\.html', h))))
    if not falta: return h
    hechos = set(re.findall(r'href="([a-z0-9-]+\.html)', h)) | {slug + '.html'}
    partes = re.split(r'(<[^>]+>)', h); pila = []
    for i, p in enumerate(partes):
        if not falta: break
        if p.startswith('<'):
            m = re.match(r'<(/?)([a-z0-9]+)', p)
            if m and m.group(2) in ('a', 'h2', 'h3', 'figcaption', 'table', 'summary', 'aside', 'button', 'script', 'style'):
                if m.group(1): pila and pila.pop()
                elif not p.endswith('/>'): pila.append(m.group(2))
            continue
        if pila or not p.strip(): continue
        for frase, url in _AUTO:
            if url in hechos: continue
            mm = re.search(r'(?<![\wáéíóúñ])' + re.escape(frase) + r'(?![\wáéíóúñ])', p)
            if mm:
                p = p[:mm.start()] + f'<a href="{url}">{frase}</a>' + p[mm.end():]; hechos.add(url); falta -= 1
                partes[i] = p; break
    return ''.join(partes)

def articulo_ed(a):
    c0 = CAT_SLUG[cats(a)[-1]]
    href, nom = SERV_REL['meta-ads' if 'Meta Ads' in cats(a) else c0]
    rel = sorted((b for b in arts if b is not a), key=lambda b: -_afin(a, b))[:3]
    pre, faqs = faq_de(a['body'])
    cuerpo_h, idx = md_ed(pre)
    cuerpo_h, rec, por_sec = recursos(cuerpo_h)
    cuerpo_h = autoenlaces(cuerpo_h, a['slug'])
    cuerpo_h = con_banners(semaforo(partir_parrafos(cuerpo_h)), c0 if c0 in GANCHO else 'estrategias', href, nom)
    f, alt = FOTO_ART[a['slug']]; w, h = _DIM[a['slug']]
    top_h = (f'<div class="ed-prog" aria-hidden="true"></div><header class="ed-top"><a class="ed-k" href="blog.html?cat={c0}">{" · ".join(cats(a))}</a>'
             f'<h1>{a["TITULO"]}</h1><p class="ed-sub">{a["DESC"]}</p>'
             f'<p class="ed-meta"><span>Por <a href="quien-es-yinet-jimenez.html">Yinet Jiménez</a></span><span>{a["FECHA"]}</span><span data-mod="{REVISADO[0]}">Revisado: {REVISADO[1]}</span><span>{a["min"]} min de lectura</span></p></header>'
             f'<div class="ed-hero"><figure><img src="img/{f}" alt="{alt}" width="{w}" height="{h}" fetchpriority="high"></figure></div>')
    resp = f'<div class="ed-resp"><b>En pocas palabras</b><p>{inl(a["RESP"])}</p></div>' if a.get('RESP') else ''
    ind = ''
    if len(idx) >= 3:
        ind = f'<details class="ed-ind"><summary><b>Índice</b><span>{len(idx)} temas{f" · {len(rec)} herramientas" if rec else ""} · toca para abrir</span></summary><ol>' + ''.join(f'<li><a href="#{s}"><span>{re.sub(r"<[^>]+>", "", t)}' + ''.join(f'<em class="ed-tag rc-{k}">{_svg(k)}{_TIPO[k]}</em>' for k in por_sec.get(s, [])) + '</span></a></li>' for s, t in idx) + '</ol></details>'
    faq_h = ''
    if faqs:
        faq_h = '<section class="ed-faq" id="preguntas-frecuentes"><h2>Preguntas frecuentes</h2>' + ''.join(
            f'<details><summary>{q}<i aria-hidden="true">+</i></summary><div>{md(r)}</div></details>' for q, r in faqs) + '</section>'
    pilar = (f'<aside class="ed-pilar"><div class="ed-pw"><img src="img/yinet-retrato.jpg" alt="Yinet Jiménez" width="64" height="64" loading="lazy" decoding="async">'
             f'<div><small>¿Lo vemos en tu negocio?</small><p class="ed-pt">Te digo qué haría yo con tus números.</p></div></div>'
             f'<ul class="ed-pok"><li>Con tu ciudad y tu presupuesto</li><li>Sin costo y sin compromiso</li><li>Respuesta en menos de 48 horas</li></ul>'
             f'<div class="ed-pb"><a href="#solicitud" class="btn btn-a">Solicitar diagnóstico</a><a class="lnk" href="{href}">Ver {nom}</a></div></aside>')
    cuerpo = top_h + f'<article class="ed-art"><div class="ed-w">{caja_recursos(rec)}{resp}{ind}<div class="ed-body">{cuerpo_h}</div>{faq_h}{pilar}{fuentes_h(a['slug'])}{AUTORA}</div></article>'
    cuerpo += f'<section class="ed-rel"><div class="ed-rel-w"><h2>Sigue leyendo</h2><div class="cards">{"".join(card(b) for b in rel)}</div></div></section>'
    t = pagina2(a['slug'], a['TITULO'] + ' | Yinet Jiménez', a['DESC'], cuerpo, 'blog.html')
    t = t.replace('</style>', ED_CSS + '</style>', 1)
    extra = ED_JS
    if 'data-hz=' in t: extra += HZ_JS
    if 'class="wg' in t: t = t.replace('</style>', WG_CSS + '</style>', 1); extra += WG_JS
    if faqs:
        fq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', md(r))}} for q, r in faqs]}
        extra += '<script type="application/ld+json">' + json.dumps(fq, ensure_ascii=False) + '</script>'
    open(OUT + a['slug'] + '.html', 'w').write(t.replace('</body>', extra + '</body>'))

for a in arts: articulo_ed(a)

# ---------------- portada del blog ----------------
def _img(a, lazy=True):
    f, alt = FOTO_ART[a['slug']]; w, h = _DIM[a['slug']]
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<div class="eb-f"><img src="img/{f}" alt="{alt}" width="{w}" height="{h}"{ld}></div>'
def _dc(a): return ' '.join(CAT_SLUG[c] for c in cats(a))
def _k(a): return f'<span class="eb-k">{cats(a)[0]}</span>'
def eb_may(a, lazy=True):
    return f'<a class="eb-may" href="{a["slug"]}.html" data-cat="{_dc(a)}">{_img(a, lazy)}<h3>{a["TITULO"]}</h3><p>{a["DESC"]}</p><span class="eb-ir">Leer la guía <i>→</i></span></a>'
def eb_men(a):
    return f'<a class="eb-men" href="{a["slug"]}.html">{_img(a)}<div>{_k(a)}<h3>{a["TITULO"]}</h3><p>{a["DESC"]}</p></div></a>'

from collections import Counter
cnt = Counter(c for a in arts for c in cats(a))
chips = f'<button type="button" aria-pressed="true" data-f="">Todo<sup>{len(arts)}</sup></button>' + ''.join(
    f'<button type="button" aria-pressed="false" data-f="{s}">{c}<sup>{cnt[c]}</sup></button>' for c, s in CAT_SLUG.items() if cnt[c])
d = arts[0]
eb = (f'<header class="eb-top"><h1><span class="nw">Blog #1 de</span> <em><span class="nw">IA aplicado</span> <span class="nw">a empresas.</span></em></h1><p>Especializados en IA, y también en ventas, Google Ads, Meta Ads, precios y estrategias. Con calculadoras '
      f'y casos reales para escuelas, clínicas, inmobiliarias, despachos, tiendas online, turismo y&nbsp;eventos.</p></header>'
      f'<div class="eb-chips" role="group" aria-label="Filtrar por tema">{chips}</div><div class="eb" id="eb">'
      f'<a class="eb-dest" href="{d["slug"]}.html">{_img(d, False)}<div>{_k(d)}<h2>{d["TITULO"]}</h2><p>{d["DESC"]}</p><span class="eb-ir">Leer la guía <i>→</i></span></div></a>')
resto = arts[1:]
for i in range(0, len(resto), 3):
    _gr = resto[i:i + 3]
    if len(_gr) == 1:  # una guía suelta al final: tarjeta ancha, sin columna vacía al lado
        d = _gr[0]
        eb += f'<a class="eb-dest eb-fin" href="{d["slug"]}.html">{_img(d)}<div>{_k(d)}<h2>{d["TITULO"]}</h2><p>{d["DESC"]}</p><span class="eb-ir">Leer la guía <i>→</i></span></div></a>'
        continue
    eb += f'<section class="eb-blq{" der" if (i // 3) % 2 else ""}">{eb_may(_gr[0])}<div class="eb-mens">{"".join(eb_men(x) for x in _gr[1:])}</div></section>'
eb += '<div class="eb-lista">' + ''.join(eb_may(a) for a in arts) + '</div></div>'
EB_JS = '''<script>(function(){var q=new URLSearchParams(location.search).get('cat')||'';var bs=document.querySelectorAll('.eb-chips button'),w=document.getElementById('eb'),cs=w.querySelectorAll('.eb-lista .eb-may');
function f(v){bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===v)});w.classList.toggle('filtrado',!!v);cs.forEach(function(c){c.style.display=!v||c.dataset.cat.split(' ').indexOf(v)>-1?'':'none'})}
bs.forEach(function(b){b.onclick=function(){f(b.dataset.f);history.replaceState(null,'',b.dataset.f?'?cat='+b.dataset.f:location.pathname)}});f(q)})();</script>'''
t = pagina2('blog', 'Blog #1 de IA aplicado a empresas | Yinet Jiménez', 'Blog especializado en IA aplicada a empresas, con guías de ventas, Google Ads, Meta Ads, precios y estrategias. Calculadoras y casos reales.', eb, 'blog.html')
open(OUT + 'blog.html', 'w').write(t.replace('</style>', ED_CSS + '</style>', 1).replace('</body>', EB_JS + '</body>'))
print('blog editorial ok', len(arts))
