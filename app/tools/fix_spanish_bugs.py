# -*- coding: utf-8 -*-
"""西语版 bug 修复 patch（切片法，避开转义匹配）"""
p = "/Users/kangzhongqi/Desktop/travel-tracker-pages/app/tools/build_spanish.py"
s = open(p, encoding="utf-8").read()

# ===== 1：L1/L3 泄题 hint 移到判定后 =====
old = """      h += '<div class="card"><div class="hint" style="margin-bottom:6px">'+(sentLv===1?'填入动词的正确形式':'翻译成西班牙语')+'</div>'
        + '<div style="font-size:14.5px;font-weight:600;margin-bottom:4px">'+(sentLv===1? it.q : it.zh||it.q)+'</div>'
        + (it.hint ? '<div class="hint" style="margin-bottom:8px">💡 '+it.hint+'</div>' : '')"""
new = """      h += '<div class="card"><div class="hint" style="margin-bottom:6px">'+(sentLv===1?'填入动词的正确形式（括号内为原形）':'翻译成西班牙语')+'</div>'
        + '<div style="font-size:14.5px;font-weight:600;margin-bottom:8px">'+it.q+'</div>'"""
assert old in s, "fix1"
s = s.replace(old, new)

old = """        document.getElementById("sf-"+i).innerHTML = '<div class="exp"><b>'+(ok?"✅":"❌")+'</b> 正确答案：'+it.ans+'</div>';
        if(Object.keys(answered).length === items.length) pushHist(sentLv===1?"L1填空":"L3翻译", Object.values(answered).filter(Boolean).length, items.length);"""
new = """        document.getElementById("sf-"+i).innerHTML = '<div class="exp"><b>'+(ok?"✅":"❌")+'</b> 正确答案：'+it.ans+(it.hint?'<br>💡 '+it.hint:'')+'</div>';
        answered[i] = ok;
        if(Object.keys(answered).length === items.length){
          pushHist(sentLv===1?"L1填空":"L3翻译", Object.values(answered).filter(Boolean).length, items.length);
          area.insertAdjacentHTML("beforeend", '<button class="btn ghost" style="margin-top:10px" id="sentAgain">再来一轮 →</button>');
          document.getElementById("sentAgain").onclick = drawSent;
        }"""
assert old in s, "fix1b"
s = s.replace(old, new)

# ===== 2：L2 重做为四选一 =====
old2 = """  } else if(sentLv === 2){
    items.forEach(function(it, i){
      var pool = it.words.slice().sort(function(){ return Math.random()-.5; });
      h += '<div class="card"><div class="hint" style="margin-bottom:6px">点击单词组成句子</div>'
        + '<div style="font-size:14px;font-weight:600;margin-bottom:8px">'+it.zh+'</div>'
        + '<div class="chips" id="sc-'+i+'" style="margin-bottom:8px"></div>'
        + '<div class="chips" id="sp2-'+i+'"></div>'
        + '<button class="btn" style="margin-top:8px" data-i="'+i+'" data-check="1">检查</button><div id="sf-'+i+'"></div></div>';
    });
  } else {"""
new2 = """  } else if(sentLv === 2){
    var allSents = [];
    for(var k2 in D.sent){ (D.sent[k2]||[]).forEach(function(x){ if(x.ans) allSents.push(x.ans); }); }
    for(var k3 in D.travel){ (D.travel[k3]||[]).forEach(function(x){ if(x.es) allSents.push(x.es); }); }
    items.forEach(function(it, i){
      var distr = allSents.filter(function(a){ return norm(a) !== norm(it.ans); }).sort(function(){ return Math.random()-.5; }).slice(0,3);
      var opts = distr.concat([it.ans]).sort(function(){ return Math.random()-.5; });
      h += '<div class="card"><div class="hint" style="margin-bottom:6px">选出正确的西班牙语表达（第 '+(i+1)+' 题）</div>'
        + '<div style="font-size:14.5px;font-weight:600;margin-bottom:8px">'+it.q+'</div>'
        + opts.map(function(o, oi){ return '<div class="opt" data-i="'+i+'" data-o="'+oi+'">'+o+'</div>'; }).join("")
        + '<div id="sf-'+i+'"></div></div>';
    });
    items2 = items;
  } else {"""
assert old2 in s, "fix2"
s = s.replace(old2, new2)

old3 = """  } else if(sentLv === 2){
    var sel = {};
    items.forEach(function(it, i){
      sel[i] = [];
      var poolEl = document.getElementById("sp2-"+i), chipEl = document.getElementById("sc-"+i);
      function render2(){
        poolEl.innerHTML = it.words.map(function(w, wi){
          var used = sel[i].indexOf(wi) >= 0;
          return '<span class="chip" data-w="'+wi+'" style="'+(used?"opacity:.3":"")+'">'+w+'</span>';
        }).join("");
        chipEl.innerHTML = sel[i].map(function(wi){ return '<span class="chip on" data-back="'+wi+'">'+it.words[wi]+'</span>'; }).join("");
        poolEl.querySelectorAll(".chip:not([data-back])").forEach(function(c){
          if(c.style.opacity === "0.3") return;
          c.onclick = function(){ sel[i].push(+c.dataset.w); render2(); };
        });
        chipEl.querySelectorAll(".chip").forEach(function(c){
          c.onclick = function(){ sel[i] = sel[i].filter(function(x){ return x !== +c.dataset.back; }); render2(); };
        });
      }
      render2();
    });
    area.querySelectorAll("button[data-check]").forEach(function(b){
      b.onclick = function(){
        var i = b.dataset.i, it = items[i];
        var built = sel[i].map(function(wi){ return it.words[wi]; }).join(" ");
        var ok = norm(built) === norm(it.ans);
        answered[i] = ok;
        document.getElementById("sf-"+i).innerHTML = '<div class="exp"><b>'+(ok?"✅":"❌")+'</b> 正确答案：'+it.ans+'</div>';
        if(Object.keys(answered).length === items.length) pushHist("L2组句", Object.values(answered).filter(Boolean).length, items.length);
      };
    });
  } else if(sentLv === 4){"""
new3 = """  } else if(sentLv === 2){
    area.querySelectorAll(".opt").forEach(function(op){
      op.onclick = function(){
        var i = op.dataset.i, oi = op.dataset.o, it = items2[i];
        if(answered[i] !== undefined) return;
        var card = op.parentNode;
        var ansIdx = -1;
        card.querySelectorAll(".opt").forEach(function(x){ if(norm(x.textContent) === norm(it.ans)) ansIdx = +x.dataset.o; });
        var ok = +oi === ansIdx;
        answered[i] = ok;
        op.classList.add(ok?"right":"wrong");
        card.querySelectorAll(".opt").forEach(function(x){ if(+x.dataset.o === ansIdx) x.classList.add("right"); });
        document.getElementById("sf-"+i).innerHTML = '<div class="exp"><b>'+(ok?"✅ 答对":"❌ 答错")+'</b>'+(ok?"":' · 正确答案：'+it.ans)+'</div>';
        if(Object.keys(answered).length === items2.length){
          pushHist("L2认读", Object.values(answered).filter(Boolean).length, items2.length);
          area.insertAdjacentHTML("beforeend", '<button class="btn ghost" style="margin-top:10px" id="sentAgain2">再来一轮 →</button>');
          document.getElementById("sentAgain2").onclick = drawSent;
        }
      };
    });
  } else if(sentLv === 4){"""
assert old3 in s, "fix3"
s = s.replace(old3, new3)

# ===== 4：L4 再来一轮 =====
old4 = """      document.getElementById("sf-0").innerHTML = '<div class="exp"><b>阅读得分：'+ok+' / '+qs.length+'</b></div>';
      pushHist("L4阅读", ok, qs.length);"""
new4 = """      document.getElementById("sf-0").innerHTML = '<div class="exp"><b>阅读得分：'+ok+' / '+qs.length+'</b><button class="btn ghost" style="margin-top:8px" id="l4again">再来一轮 →</button></div>';
      document.getElementById("l4again").onclick = drawSent;
      pushHist("L4阅读", ok, qs.length);"""
assert old4 in s, "fix4"
s = s.replace(old4, new4)

s = s.replace('2:"L2 点击组句"', '2:"L2 四选一认读"')
s = s.replace("L1 变位填空 → L2 点击组句 → L3 中译西 → L4 阅读理解", "L1 变位填空 → L2 四选一认读 → L3 中译西 → L4 阅读理解")

# ===== 3：小测“再来一轮”改事件绑定（切片替换整段 onclick）=====
i = s.find("再来一轮</button></div>';")
assert i > 0, "quiz btn not found"
j = s.rfind('<button class="btn" style="margin-top:14px" ', 0, i)
assert j > 0 and i - j < 400, "quiz btn range err: " + repr(s[j:i][:120])
s = s[:j] + '<button class="btn" style="margin-top:14px" id="quizAgain">再来一轮</button></div>\';' + s[i + len("再来一轮</button></div>';"):]
# draw() 结尾追加绑定
i_q = s.index('document.getElementById("qStart").onclick = function(){')
marker = "  draw();\n};"
i_draw_end = s.index(marker, i_q)
s = s[:i_draw_end] + """  draw();
  setTimeout(function(){
    var ag = document.getElementById("quizAgain");
    if(ag) ag.onclick = function(){
      document.getElementById("qSetup").style.display = "";
      document.getElementById("qBody").style.display = "none";
    };
  }, 1200);
};""" + s[i_draw_end + len(marker):]

# ===== 7：items2 声明 =====
old7 = """function drawSent(){
  var area = document.getElementById("sentArea");"""
new7 = """var items2 = [];
function drawSent(){
  var area = document.getElementById("sentArea");"""
assert old7 in s, "fix7"
s = s.replace(old7, new7)

open(p, "w", encoding="utf-8").write(s)
print("全部修复写入完成")
