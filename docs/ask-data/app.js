"use strict";
const $ = (id) => document.getElementById(id);
const chat = $("chat"), category = $("category"), question = $("question"), prompt = $("prompt");
let data;

function normalize(text) {
  return text.toLowerCase().replace(/[^\p{L}\p{N}_\s]/gu, " ").trim().replace(/\s+/g, " ");
}

function findAnswer(text, answers) {
  const key = normalize(text);
  return Object.hasOwn(answers, key) ? answers[key] : {
    answer: "This question is not yet supported. Please select a business question from the sidebar and ask one question at a time.",
    source: ""
  };
}

function inline(parent, text) {
  const parts = text.split(/(\*\*.+?\*\*)/g);
  for (const part of parts) {
    if (part.startsWith("**") && part.endsWith("**")) {
      const strong = document.createElement("strong");
      strong.textContent = part.slice(2, -2);
      parent.append(strong);
    } else parent.append(document.createTextNode(part));
  }
}

function renderAnswer(bubble, text) {
  const lines = text.split(/\r?\n/);
  for (let i = 0; i < lines.length;) {
    const line = lines[i].trim();
    if (!line) { i++; continue; }
    if (line.startsWith("### ")) {
      const heading = document.createElement("h3"); inline(heading, line.slice(4)); bubble.append(heading); i++; continue;
    }
    if (line.startsWith("|") && lines[i + 1]?.trim().startsWith("|")) {
      const wrap = document.createElement("div"); wrap.className = "table-wrap";
      const table = document.createElement("table"), thead = document.createElement("thead"), tbody = document.createElement("tbody");
      const row = (str, kind) => {
        const tr = document.createElement("tr");
        str.trim().replace(/^\||\|$/g,"").split("|").forEach(value => {
          const cell = document.createElement(kind); inline(cell,value.trim()); tr.append(cell);
        });
        return tr;
      };
      thead.append(row(line,"th")); i += 2;
      while (i < lines.length && lines[i].trim().startsWith("|")) tbody.append(row(lines[i++],"td"));
      table.append(thead,tbody); wrap.append(table); bubble.append(wrap); continue;
    }
    if (line.startsWith("- ")) {
      const ul = document.createElement("ul");
      while (i < lines.length && lines[i].trim().startsWith("- ")) {
        const li = document.createElement("li"); inline(li,lines[i++].trim().slice(2)); ul.append(li);
      }
      bubble.append(ul); continue;
    }
    const paragraph = document.createElement("p");
    inline(paragraph,line); bubble.append(paragraph); i++;
  }
}

function appendMessage(role, text, source="") {
  const message=document.createElement("div"); message.className="message "+role;
  const bubble=document.createElement("div"); bubble.className="bubble";
  if (role==="assistant") {
    const avatar=document.createElement("div"); avatar.className="avatar"; avatar.setAttribute("aria-hidden","true"); avatar.textContent="◐";
    message.append(avatar); renderAnswer(bubble,text);
    if (source) { const el=document.createElement("div"); el.className="source"; el.textContent=source; bubble.append(el); }
  } else bubble.textContent=text;
  message.append(bubble); chat.append(message);
}

function ask(text) {
  text = text.trim();
  if (!text || !data) return;
  $("welcome").hidden=true;
  appendMessage("user",text);
  const result=findAnswer(text,data.answers);
  appendMessage("assistant",result.answer,result.source);
  prompt.value="";
  chat.scrollTop=chat.scrollHeight;
}

function fillQuestions() {
  question.replaceChildren();
  data.categories[category.value].forEach(text => {
    const option=document.createElement("option");option.value=text;option.textContent=text;question.append(option);
  });
}

function setup(result) {
  data=result;
  for (const cat of Object.keys(data.categories)) {
    const option=document.createElement("option");option.value=cat;option.textContent=cat;category.append(option);
  }
  fillQuestions();
  const highlights=[
    ["Unit Economics","Are night orders profitable?"],
    ["Unit Economics","Which city is closest to break-even?"],
    ["Experiment Analysis","Did free delivery work?"],
    ["Demand Forecast","What is the night demand forecast?"],
    ["Customer Behaviour","Do night users order more during the day?"],
    ["Business Overview","How many night orders?"]
  ];
  for (const [label,text] of highlights) {
    const btn=document.createElement("button");btn.type="button";btn.className="suggestion";
    const small=document.createElement("small");small.textContent=label;
    const span=document.createElement("span");span.textContent=text;
    btn.append(small,span);btn.addEventListener("click",()=>ask(text));$("suggestions").append(btn);
  }
  category.addEventListener("change",fillQuestions);
  $("ask-selected").addEventListener("click",()=>ask(question.value));
  $("question-form").addEventListener("submit",e=>{e.preventDefault();ask(prompt.value);});
  $("clear").addEventListener("click",()=>{
    chat.querySelectorAll(".message").forEach(node=>node.remove());$("welcome").hidden=false;prompt.value="";
  });
  $("ask-selected").disabled=false;prompt.disabled=false;$("send").disabled=false;$("status").textContent="";
}

if (typeof module !== "undefined") module.exports = {normalize,findAnswer};
fetch("answers.json").then(response=>{
  if (!response.ok) throw new Error("Unable to load the validated snapshot.");
  return response.json();
}).then(setup).catch(()=>{$("status").textContent="The analytical snapshot could not load. Please refresh the page.";});
