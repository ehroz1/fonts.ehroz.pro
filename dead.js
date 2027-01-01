/* Отжившие шрифты. Поля те же, что у ALL и EXT в search.html.
   Чтобы отправить шрифт сюда, перенесите его строку из search.html; чтобы вернуть, обратно.
   Главная и «Похожие» скрывают их сами по slug. */
const DEAD = [
["Comic Sans MS","'f-medeo-sans', sans-serif",400,"odd",0,65,400,700,"norm","head logo",1,"comic-sans-ms",["ru","uk","tr","en"],0,2,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/comic-sans-ms","w",[7.14,0.86],[3.293,0.88]],
["Segoe Print","'f-medeo-sans', sans-serif",400,"odd",0,63,400,700,"norm","head logo",1,"segoe-print",["ru","uk","tr","en"],0,2,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/segoe-print","w",[5.913,1.173],[3.48,1.24]],
["Segoe Script","'f-medeo-sans', sans-serif",400,"odd",0,60,400,700,"norm","head logo",1,"segoe-script",["ru","uk","tr","en"],0,2,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/segoe-script","w",[6.493,1.047],[4.0,1.107]],
["Ink Free","'f-medeo-sans', sans-serif",400,"odd",0,69,0,0,"norm","head logo",1,"ink-free",["ru","uk","tr","en"],0,1,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/ink-free","w",[3.88,0.887],[2.893,1.033]],
["MV Boli","'f-medeo-sans', sans-serif",400,"odd",0,67,0,0,"norm","head logo",0,"mv-boli",["en"],0,1,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/mv-boli","w",[3.847,0.827],0],
["Gabriola","'f-medeo-sans', sans-serif",400,"odd",0,84,0,0,"thin","head logo",1,"gabriola",["ru","uk","tr","en"],0,1,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/gabriola","w",[2.727,0.733],[2.1,0.967]],
["Andy","'f-medeo-sans', sans-serif",400,"odd",0,76,0,0,"thin","head logo",1,"andy",["ru","uk","en"],0,2,"",0,"Monotype","https://www.myfonts.com/search?query=Andy","s",[1.913,1.013],[2.68,1.007]],
["Obelix Pro","'f-medeo-sans', sans-serif",400,"odd",0,51,0,0,"wide","head logo",0,"obelix-pro",["en"],0,1,"",0,"vallex","","n",[6.593,1.153],0],
["Komika Title","'f-medeo-sans', sans-serif",400,"odd",0,55,0,0,"wide","head logo",1,"komika-title",["ru","uk","en"],0,1,"",0,"Apostrophic Labs","","n",[7.227,0.96],[4.673,1.153]],
["F77 Minecraft","'f-medeo-sans', sans-serif",400,"odd",0,53,0,0,"wide","head logo",1,"f77-minecraft",["ru","kk","tg","ky","uk","tr","en"],0,1,"",0,"Se7enty-Se7en","https://fontstruct.com/fontstructions/show/1500385/f77-minecraft","f",[8.68,0.933],[3.807,1.06]],
["Calibri","'f-medeo-sans', sans-serif",400,"sans",0,71,300,700,"thin","text",1,"calibri",["ru","kk","tg","ky","uk","tr","en"],0,6,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/calibri","w",[2.627,0.74],[2.887,0.907]],
["Cambria","'f-medeo-sans', sans-serif",400,"serif",0,68,400,700,"norm","text",1,"cambria",["ru","kk","tg","ky","uk","tr","en"],0,4,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/cambria","w",[3.667,0.76],[3.08,0.967]],
["Candara","'f-medeo-sans', sans-serif",400,"sans",0,69,300,700,"norm","text",1,"candara",["ru","uk","tr","en"],0,6,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/candara","w",[3.52,0.76],[3.0,0.953]],
["Constantia","'f-medeo-sans', sans-serif",400,"serif",0,68,400,700,"norm","text",1,"constantia",["ru","uk","tr","en"],0,4,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/constantia","w",[4.753,0.767],[3.093,1.027]],
["Corbel","'f-medeo-sans', sans-serif",400,"sans",0,70,300,700,"norm","text",1,"corbel",["ru","uk","tr","en"],0,6,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/corbel","w",[2.773,0.773],[2.98,0.987]],
["Lucida Console","'f-medeo-sans', sans-serif",400,"odd",0,58,0,0,"wide","head logo",1,"lucida-console",["ru","uk","tr","en"],0,1,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/lucida-console","w",[8.487,0.84],[3.067,0.967]],
["Lucida Sans Unicode","'f-medeo-sans', sans-serif",400,"sans",0,63,0,0,"norm","text",1,"lucida-sans-unicode",["ru","uk","tr","en"],0,1,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/lucida-sans-unicode","w",[9.96,0.84],[3.36,0.967]],
["Palatino Linotype","'f-medeo-sans', sans-serif",400,"serif",0,67,400,700,"norm","text",1,"palatino-linotype",["ru","kk","tg","ky","uk","tr","en"],0,4,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/palatino-linotype","w",[7.907,1.06],[3.3,1.06]],
["Sylfaen","'f-medeo-sans', sans-serif",400,"serif",0,70,0,0,"norm","text",1,"sylfaen",["ru","uk","tr","en"],0,1,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/sylfaen","w",[3.127,1.02],[3.0,0.96]],
["Mongolian Baiti","'f-medeo-sans', sans-serif",400,"serif",0,72,0,0,"thin","text",0,"mongolian-baiti",["en"],0,1,"",0,"Microsoft","https://learn.microsoft.com/en-us/typography/font-list/mongolian-baiti","w",[6.633,0.96],0],
["Carlito","'f-carlito', sans-serif",400,"sans",0,67,400,700,"thin","text",1,"carlito",["ru","kk","tg","ky","uk","tr","en"],0,4,"",0,"Лукаш Дзедзич"],
["Caladea","'f-caladea', serif",400,"serif",0,68,400,700,"norm","text",0,"caladea",["tr","en"],0,4,"",0,"Huerta Tipográfica"],
["Liberation Sans","'f-liberation-sans', sans-serif",400,"sans",0,63,400,700,"norm","text",1,"liberation-sans",["ru","kk","tg","ky","uk","tr","en"],0,4,"",0,"Стив Маттесон, Ascender"],
["Liberation Serif","'f-liberation-serif', serif",400,"serif",0,67,400,700,"norm","text",1,"liberation-serif",["ru","kk","tg","ky","uk","tr","en"],0,4,"",0,"Стив Маттесон, Ascender"],
["Liberation Mono","'f-liberation-mono', sans-serif",400,"odd",0,49,400,700,"wide","text",1,"liberation-mono",["ru","kk","tg","ky","uk","tr","en"],0,4,"",0,"Ascender, Red Hat"],
["Liberation Sans Narrow","'f-medeo-sans', sans-serif",400,"sans",0,77,400,700,"thin","head text",1,"liberation-sans-narrow",["ru","uk","tr","en"],0,4,"",0,"Ascender, Oracle","https://github.com/liberationfonts","f",[8.627,0.787],[2.653,0.987]],
["DejaVu Sans","'f-dejavu-sans', sans-serif",400,"sans",0,58,200,700,"wide","text",1,"dejavu-sans",["ru","kk","tg","ky","uk","tr","en"],0,9,"",0,"Команда DejaVu"],
["DejaVu Serif","'f-dejavu-serif', serif",400,"serif",0,58,400,700,"wide","text",1,"dejavu-serif",["ru","kk","tg","ky","uk","tr","en"],0,8,"",0,"Команда DejaVu"],
["DejaVu Sans Mono","'f-dejavu-sans-mono', sans-serif",400,"odd",0,45,400,700,"wide","text",1,"dejavu-sans-mono",["ru","kk","ky","uk","tr","en"],0,4,"",0,"Команда DejaVu"]
];
const isDead = (slug) => DEAD.some((f) => f[11] === slug);
