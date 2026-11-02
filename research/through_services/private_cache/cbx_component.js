(self.webpackChunkcbx=self.webpackChunkcbx||[]).push([[3303],{19062:function(e,t,n){"use strict";var a=n(24994);t.A=void 0;var r=a(n(19651)),i=n(74848);t.A=(0,r.default)((0,i.jsx)("path",{d:"M14.71 6.71a.9959.9959 0 0 0-1.41 0L8.71 11.3c-.39.39-.39 1.02 0 1.41l4.59 4.59c.39.39 1.02.39 1.41 0 .39-.39.39-1.02 0-1.41L10.83 12l3.88-3.88c.39-.39.38-1.03 0-1.41"}),"ChevronLeftRounded")},67316:function(e,t,n){"use strict";var a=n(24994);t.A=void 0;var r=a(n(19651)),i=n(74848);t.A=(0,r.default)((0,i.jsx)("path",{d:"M10 6 8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"}),"ChevronRightOutlined")},57050:function(e,t,n){"use strict";var a=n(24994);t.A=void 0;var r=a(n(19651)),i=n(74848);t.A=(0,r.default)((0,i.jsx)("path",{d:"M13.5 5.5c1.1 0 2-.9 2-2s-.9-2-2-2-2 .9-2 2 .9 2 2 2M9.8 8.9 7 23h2.1l1.8-8 2.1 2v6h2v-7.5l-2.1-2 .6-3C14.8 12 16.8 13 19 13v-2c-1.9 0-3.5-1-4.3-2.4l-1-1.6c-.4-.6-1-1-1.7-1-.3 0-.5.1-.8.1L6 8.3V13h2V9.6z"}),"DirectionsWalk")},98867:function(e){e.exports=function(){"use strict";return function(e,t){t.prototype.isSameOrAfter=function(e,t){return this.isSame(e,t)||this.isAfter(e,t)}}}()},19772:function(e,t,n){"use strict";var a=n(24994);t.Dd=function(e){var t=e.category,n=e.action,a=e.label,r=e.value,i=e.nonInteraction,o=void 0!==i&&i,l=e.transport,c=e.hitCallback,m=e.callbackTimeout,d=void 0===m?1e3:m;if("undefined"!=typeof window&&window.ga){var u={eventCategory:t,eventAction:n,eventLabel:a,eventValue:r,nonInteraction:o,transport:l};c&&"function"==typeof c&&(u.hitCallback=s(c,d)),window.ga("send","event",u)}};var r=a(n(94634)),i=a(n(54893)),o=a(n(96540)),l=a(n(5556)),s=function(e,t){void 0===t&&(t=1e3);var n=!1,a=function(){n||(n=!0,e())};return setTimeout(a,t),a};function c(e){var t=e.eventCategory,n=e.eventAction,a=e.eventLabel,l=e.eventValue,s=(0,i.default)(e,["eventCategory","eventAction","eventLabel","eventValue"]);return o.default.createElement("a",(0,r.default)({},s,{onClick:function(r){"function"==typeof e.onClick&&e.onClick(r);var i=!0;return(0!==r.button||r.altKey||r.ctrlKey||r.metaKey||r.shiftKey||r.defaultPrevented)&&(i=!1),e.target&&"_self"!==e.target.toLowerCase()&&(i=!1),window.ga?window.ga("send","event",{eventCategory:t||"Outbound Link",eventAction:n||"click",eventLabel:a||e.href,eventValue:l,transport:i?"beacon":"",hitCallback:function(){i&&(document.location=e.href)}}):i&&(document.location=e.href),!1}}))}c.propTypes={href:l.default.string,target:l.default.string,eventCategory:l.default.string,eventAction:l.default.string,eventLabel:l.default.string,eventValue:l.default.number,onClick:l.default.func}},43806:function(e,t,n){"use strict";n.d(t,{D:function(){return f}});var a=n(96540),r=n(69067),i=n(14073),o=n(27428),l=n(24755),s=n(32389);const c=(e,t)=>e[0].promotionitems.map((e=>({src:e.backgroundImage.url,alt:e[`description_${t}`],link:e.link})));function m(e){let{ids:t}=e;const{i18n:{language:n}}=(0,s.useTranslation)(),{0:r,1:i}=(0,a.useState)([]);return(0,a.useEffect)((()=>{(async()=>{try{const e=await async function(e){let{locale:t,ids:n}=e;const a=(await Promise.all(n.map((e=>fetch(`https://content.crossborderxpress.com/promotions?id=${e}`).then((e=>e.json())))))).find((e=>e&&e.length>0));return a?c(a,t):[]}({locale:n,ids:t});i(e)}catch(e){console.log(e)}})()}),[n]),{campaignImages:r}}var d=n(89128);const u={background:"#fff",width:8,height:8,display:"inline-block",margin:"0 8px",borderRadius:"100%",background:"#DCDBDB",cursor:"pointer"},p={...u,width:12,height:12,background:"#EF60A3"};function g(e){let{onClickHandler:t,isSelected:n,index:r,label:i}=e;return n?a.createElement("li",{style:p,title:`Selected: ${i} ${r+1}`,"aria-label":`Selected: ${i} ${r+1}`}):a.createElement("li",{style:u,onClick:t,onKeyDown:t,value:r,key:r,role:"button",tabIndex:0,title:`${i} ${r+1}`,"aria-label":`${i} ${r+1}`})}function h(e){let{images:t,maxWidth:n,aspectRatio:i="4/3"}=e;const{0:l,1:s}=(0,a.useState)(0);return 0===t.length?a.createElement(r.A,null):a.createElement(r.A,{sx:{maxWidth:n,mx:n?"auto":void 0}},a.createElement(r.A,{sx:{borderRadius:"12px",overflow:"hidden",boxShadow:"0px 4px 20px rgba(0, 0, 0, 0.08)","& .carousel .slide":{background:"transparent"}}},a.createElement(o.FN,{autoPlay:!0,dynamicHeight:!1,infiniteLoop:!0,interval:4e3,showArrows:!1,showStatus:!1,showIndicators:!1,showThumbs:!1,swipeable:!0,stopOnHover:!0,selectedItem:l,onChange:s,transitionTime:500},t.map((e=>{var t,n;return a.createElement("div",{key:e.alt},a.createElement("a",{href:e.link,style:{display:"block"}},a.createElement(r.A,{sx:{width:"100%",aspectRatio:i,position:"relative",overflow:"hidden"}},a.createElement(r.A,{component:"img",src:null!==(t=e.src)&&void 0!==t?t:e.backgroundImage,alt:"","aria-hidden":"true",sx:{position:"absolute",inset:0,width:"100%",height:"100%",objectFit:"cover",filter:"blur(24px) brightness(0.7)",transform:"scale(1.15)"}}),a.createElement(r.A,{component:"img",src:null!==(n=e.src)&&void 0!==n?n:e.backgroundImage,alt:e.alt,sx:{position:"absolute",inset:0,width:"100%",height:"100%",objectFit:"contain",zIndex:1}}))))})))),t.length>1&&a.createElement(r.A,{sx:{display:"flex",justifyContent:"center",alignItems:"center",mt:1.5}},t.map(((e,t)=>a.createElement(g,{key:t,onClickHandler:()=>s(t),isSelected:t===l,index:t,label:`Slide ${t+1}`})))))}function x(e){let{ids:t,country:n,maxWidth:r,aspectRatio:i}=e;const{location:o}=(0,d.A)(),{campaignImages:l}=m({ids:t});return n&&(null==o?void 0:o.request_country)!==n?null:a.createElement(h,{images:l,maxWidth:r,aspectRatio:i})}function f(e){let{ids:t,images:n,items:o,maxWidth:s,country:c,displayMex:m,displayGlobal:d,title:u,subtitle:p,aspectRatio:g}=e;const{i18n:{language:f}}=(0,l.useTranslation)(),v=!(null==t||!t.length),A="es"===f,y=null!=n?n:o;if(void 0!==m||void 0!==d){if(A&&!m)return null;if(!A&&!d)return null}return a.createElement(r.A,{py:v?0:6},u&&a.createElement(i.A,{color:"primary.light",fontFamily:"Gotham-Medium",fontSize:16,textAlign:"center",mb:1.5},u),p&&a.createElement(i.A,{color:"primary",fontFamily:"Gotham-Medium",fontSize:32,textAlign:"center",mb:3},p),y?a.createElement(h,{images:y,maxWidth:s,aspectRatio:g}):t?a.createElement(x,{ids:t,country:c,maxWidth:s,aspectRatio:g}):null)}},97896:function(e,t,n){"use strict";n.d(t,{Y:function(){return f}});var a=n(96540),r=n(24794),i=n(24755),o=n(9483),l=n(55948),s=n(14073),c=n(56655),m=n(60538),d=n(69067),u=n(90815),p=n(52848),g=n(86990),h=n(89059);function x(e){let{i18n_label:t,i18n_tooltip_label:n,link:r,underline:o=!1,tooltip:m=!1,fmmEnabled:d=!1}=e;const{t:u}=(0,i.useTranslation)(),p=o&&!!r&&("/generate-fmm"!==r||"/generate-fmm"===r&&d);return a.createElement("li",null,a.createElement(s.A,{color:"secondary.light",variant:"body2",fontSize:"14px",lineHeight:"1em",sx:{gap:"4px",display:"flex",alignItems:"center",textDecoration:p?"underline":"none","&:hover":{cursor:p?"pointer":"default"}},onClick:()=>{p&&window.open(r,"_blank")}},u(t),m&&!!n&&a.createElement(c.A,{title:u(n)},a.createElement(l.A,{fontSize:"small",color:"primary"}))))}function f(e){let{type:t,widgetView:n=!1,fmmEnabled:l=!1}=e;const{t:c}=(0,i.useTranslation)(),{0:f,1:v}=(0,a.useState)(!!n),A=(0,h.A)({type:t});return A?a.createElement(m.A,{sx:{padding:"16px",minWidth:{xs:240,md:"100%"},minHeight:300,height:f?"100%":"auto",borderRadius:"8px",border:"3px solid transparent","&:hover":{transition:"border 300ms ease",border:"3px solid rgba(239, 96, 163, 1)"},bgcolor:"white"}},a.createElement(d.A,{height:"100%",display:"flex",minHeight:310,flexDirection:"column",justifyContent:"space-between"},a.createElement("img",{src:`/images/${A.image}`,alt:A.key,style:{width:"100%",height:"auto",objectFit:"cover",aspectRatio:"21/9",borderRadius:"8px"}}),a.createElement(u.A,{mt:"12px"},a.createElement(s.A,{variant:"h3",color:"primary",fontFamily:"Gotham-Bold",fontSize:"24px",gutterBottom:!0},c(A.i18n_title)),a.createElement(s.A,{fontSize:"14px",color:"#333334",lineHeight:"20px",sx:{a:{color:"#EF60A3",textDecoration:"underline"}}},a.createElement(i.Trans,{i18nKey:A.i18n_description,components:[a.createElement(r.Link,{to:"/requirements"})]}))),a.createElement(p.A,{in:f,sx:{margin:f?"12px 0 24px 0":"12px 0px 0px 0px"}},a.createElement(u.A,{direction:"column",gap:"12px"},a.createElement(u.A,{backgroundColor:"#FBFBFB",border:"solid 1px #BABABA",borderRadius:"1em",px:"1em",py:"1em",gap:"1em"},a.createElement(s.A,{color:"primary",variant:"body2",fontFamily:"Gotham-Medium",fontSize:"16px"},c("to_mexico")),a.createElement("ul",{style:{marginLeft:"24px",marginBottom:0}},A.toMexico.map(((e,t)=>a.createElement(x,Object.assign({},e,{key:`${e.i18n_label}-${t}`,fmmEnabled:l})))))),a.createElement(u.A,{backgroundColor:"#FBFBFB",border:"solid 1px #BABABA",borderRadius:"1em",px:"1em",py:"1em",gap:"1em"},a.createElement(s.A,{color:"primary",variant:"body2",fontFamily:"Gotham-Medium",fontSize:"16px"},c("to_usa")),a.createElement("ul",{style:{marginLeft:"24px",marginBottom:0}},A.toUSA.map(((e,t)=>a.createElement(x,Object.assign({},e,{key:`${e.i18n_label}-${t}`})))))),(null==A?void 0:A.i18n_note)&&a.createElement(s.A,{color:"secondary.light",variant:"body2",fontSize:"12px"},c(A.i18n_note)))),!n&&a.createElement(g.A,{sx:{"& span":{transform:f?"rotate(180deg)":""}},size:"small",color:"primary",variant:"outlined",endIcon:a.createElement(o.A,null),onClick:()=>v(!f)},c(f?"see_less":"see_more")))):null}},12928:function(e,t,n){"use strict";n.d(t,{A:function(){return E}});var a=n(96540),r=n(38267),i=n(37384),o=n(19407),l=n(3474),s=e=>{let{disableButton:t}=e;return r.AH`
    display: flex;
    position: relative;
    overflow: hidden;
    margin-right: 26px;
    width: 100px;
    height: 32px;
    border-radius: 4px;
    transform: translate3d(0, 0, 0);
    cursor: pointer;

    ${o.$_.sm`
      margin-right: 0;
    `}

    ${t&&r.AH`
      opacity: 0.7;
    `}
  `},c=e=>{let{isBuying:t,isCancel:n}=e;return r.AH`
    display: flex;
    color: ${l.UE};
    width: 200px;
    height: 32px;
    font-size: ${(0,o.D0)("16px")};
    line-height: ${(0,o.D0)("32px")};
    transition: transform 0.3s ease-in-out;
    will-change: transform;
    transform: translate3d(-100px, 0, 0);

    ${t&&r.AH`
      transform: translate3d(-200px, 0, 0);
    `}

    ${n&&r.AH`
      transform: translate3d(0, 0, 0);
    `}
  `},m=r.AH`
    display: flex;
    justify-content: center;
    align-items: center;
    flex: 0 0 100px;
    height: 32px;
    background-color: ${l.Qt};
  `,d=r.AH`
    display: flex;
    justify-content: center;
    align-items: center;
    flex: 0 0 100px;
    height: 32px;
    background-color: ${l.NG};
  `,u=r.AH`
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    flex: 0 0 100px;
    height: 32px;
    background-color: rgba(0, 128, 0, 0.4);
  `,p=e=>{let{progress:t}=e;return r.AH`
    position: absolute;
    background-color: green;
    top: 0;
    left: 0;
    width: ${t||0}%;
    height: 33px;
    transition: width 0.5s linear;
  `},g=r.AH`
    z-index: 2;
  `;const h=r.Ay.div`${s}`,x=r.Ay.div`${c}`,f=r.Ay.div`${m}`,v=r.Ay.div`${d}`,A=r.Ay.div`${u}`,y=r.Ay.div`${p}`,b=(0,r.Ay)(i.A)`${g}`;var E=e=>{let{className:t,cancelLabel:n,continueLabel:r,buttonAction:i,isBuying:o,isCancel:l,buyLabel:s,progress:c,disableButton:m}=e;return a.createElement(h,{className:t,onClick:m?void 0:i,disableButton:m},a.createElement(x,{isBuying:o,isCancel:l},a.createElement(f,null,n),a.createElement(v,null,r),a.createElement(A,null,a.createElement(b,null,s),a.createElement(y,{progress:c}))))}},44269:function(e,t,n){"use strict";n.d(t,{A:function(){return g}});var a=n(96540),r=n(38267),i=n(37384),o=n(3474),l=e=>{let{fixAutofill:t}=e;return r.AH`
    margin-bottom: 24px;

    input:-webkit-autofill,
    input:-webkit-autofill:hover,
    input:-webkit-autofill:focus,
    input:-webkit-autofill:active  {
        box-shadow: 0 0 0 30px ${t} inset;
    }
  `},s=e=>{let{status:t}=e;return r.AH`
    font-size: 10px;
    color: ${o.yi};
    margin-top: 2px;
    opacity: 0.7;

    ${t>0&&r.AH`
        color: ${2===t?"red":"green"};
        opacity: 1;
      `};
  `},c=r.AH`
    border: 0;
    border-radius: 0;
    outline: none;
    margin: 0;
    padding: 0;
    border-bottom: 1px solid #ccc;
    width: 100%;
    color: ${o.yi};
    background-color: transparent;

    &:focus {
      border-bottom: 1px solid ${o.yi};
    }
  `;const m=r.Ay.div`${l}`,d=(0,r.Ay)(i.A).attrs({bold:!0})`${s}`,u=r.Ay.input`${c}`,p=e=>{let{type:t,label:n,className:r,placeHolder:i,reference:o,value:l,onChange:s,name:c,status:p,fixAutofill:g,disableAutocomplete:h,autoComplete:x,isRequired:f,accept:v,labelPosition:A="bottom",style:y}=e;return a.createElement(m,{className:r,fixAutofill:g},"top"===A?a.createElement(d,{style:{color:"#272031",fontFamily:"Gotham-Book",fontSize:14,marginBottom:12}},n):null,"area"===t?a.createElement("textarea",{accept:v,placeholder:i,innerRef:o,value:l,name:c,onChange:s,autoComplete:h?"off":x,required:f,style:y}):a.createElement(u,{accept:v,type:t,placeholder:i,innerRef:o,value:l,name:c,onChange:s,autoComplete:h?"off":x,required:f,style:y}),"bottom"===A?a.createElement(d,{status:p},n):null)};p.defaultProps={type:"text",fixAutofill:o.UE,autoComplete:"on"};var g=p},9513:function(e,t,n){"use strict";n.d(t,{A:function(){return s}});var a=n(96540),r=n(38267),i=n(24794),o=r.AH`
    text-decoration: none;
    background-color: transparent;
    -webkit-text-decoration-skip: objects;

    &:hover {
      color: inherit;
      text-decoration: none;
    }

    &:not([href]):not([tabindex]) {
      color: inherit;
      text-decoration: none;
    }

    &:not([href]):not([tabindex]):hover,
    a:not([href]):not([tabindex]):focus {
      color: inherit;
      text-decoration: none;
    }

    &:not([href]):not([tabindex]):focus {
      outline: 0;
    }
  `;const l=(0,r.Ay)(i.Link)`${o}`;var s=e=>{const{preloadDisabled:t,children:n,href:r,lastItem:i,isMobile:o,isActive:s,...c}=e;return t?a.createElement("a",Object.assign({href:r},c),n):a.createElement(l,Object.assign({to:r},c),n)}},44945:function(e,t,n){"use strict";n.r(t),n.d(t,{default:function(){return Nl}});var a=n(24755),r=n(96540),i=n(68154),o=n(8640),l=n(32913),s=n(77387),c=n(69067),m=n(97834),d=n(58168),u=n(98587),p=n(37340),g=n(44675),h=n(2778),x=n(15327),f=n(74848);const v=["initialWidth","width"],A=["xs","sm","md","lg","xl"],y=(e,t,n=!0)=>n?A.indexOf(e)<=A.indexOf(t):A.indexOf(e)<A.indexOf(t),b=(e,t,n=!1)=>n?A.indexOf(t)<=A.indexOf(e):A.indexOf(t)<A.indexOf(e);var E=((e={})=>t=>{const{withTheme:n=!1,noSSR:a=!1,initialWidth:i}=e;return function(e){const o=(0,g.A)(),l=e.theme||o,s=(0,p.A)({theme:l,name:"MuiWithWidth",props:e}),{initialWidth:c,width:m}=s,A=(0,u.A)(s,v),[y,b]=r.useState(!1);(0,h.A)((()=>{b(!0)}),[]);const E=l.breakpoints.keys.slice().reverse().reduce(((e,t)=>{const n=(0,x.A)(l.breakpoints.up(t));return!e&&n?t:e}),null),w=(0,d.A)({width:m||(y||a?E:void 0)||c||i},n?{theme:l}:{},A);return void 0===w.width?null:(0,f.jsx)(t,(0,d.A)({},w))}})()((function(e){const{children:t,only:n,width:a}=e,i=(0,g.A)();let o=!0;if(n)if(Array.isArray(n))for(let r=0;r<n.length;r+=1){if(a===n[r]){o=!1;break}}else n&&a===n&&(o=!1);if(o)for(let r=0;r<i.breakpoints.keys.length;r+=1){const t=i.breakpoints.keys[r],n=e[`${t}Up`],l=e[`${t}Down`];if(n&&y(t,a)||l&&b(t,a)){o=!1;break}}return o?(0,f.jsx)(r.Fragment,{children:t}):null})),w=n(34164),$=n(64111),_=n(28466),k=n(11848),C=n(27553),S=n(17245);function F(e){return(0,S.Ay)("PrivateHiddenCss",e)}(0,C.A)("PrivateHiddenCss",["root","xlDown","xlUp","onlyXl","lgDown","lgUp","onlyLg","mdDown","mdUp","onlyMd","smDown","smUp","onlySm","xsDown","xsUp","onlyXs"]);const z=["children","className","only"],I=(0,k.Ay)("div",{name:"PrivateHiddenCss",slot:"Root"})((({theme:e,ownerState:t})=>{const n={display:"none"};return(0,d.A)({},t.breakpoints.map((({breakpoint:t,dir:a})=>"only"===a?{[e.breakpoints.only(t)]:n}:"up"===a?{[e.breakpoints.up(t)]:n}:{[e.breakpoints.down(t)]:n})).reduce(((e,t)=>(Object.keys(t).forEach((n=>{e[n]=t[n]})),e)),{}))}));var M=function(e){const{children:t,className:n,only:a}=e,r=(0,u.A)(e,z),i=(0,g.A)(),o=[];for(let c=0;c<i.breakpoints.keys.length;c+=1){const e=i.breakpoints.keys[c],t=r[`${e}Up`],n=r[`${e}Down`];t&&o.push({breakpoint:e,dir:"up"}),n&&o.push({breakpoint:e,dir:"down"})}if(a){(Array.isArray(a)?a:[a]).forEach((e=>{o.push({breakpoint:e,dir:"only"})}))}const l=(0,d.A)({},e,{breakpoints:o}),s=(e=>{const{classes:t,breakpoints:n}=e,a={root:["root",...n.map((({breakpoint:e,dir:t})=>"only"===t?`${t}${(0,_.A)(e)}`:`${e}${(0,_.A)(t)}`))]};return(0,$.A)(a,F,t)})(l);return(0,f.jsx)(I,{className:(0,w.A)(s.root,n),ownerState:l,children:t})};const H=["implementation","lgDown","lgUp","mdDown","mdUp","smDown","smUp","xlDown","xlUp","xsDown","xsUp"];var D=function(e){const{implementation:t="js",lgDown:n=!1,lgUp:a=!1,mdDown:r=!1,mdUp:i=!1,smDown:o=!1,smUp:l=!1,xlDown:s=!1,xlUp:c=!1,xsDown:m=!1,xsUp:p=!1}=e,g=(0,u.A)(e,H);return"js"===t?(0,f.jsx)(E,(0,d.A)({lgDown:n,lgUp:a,mdDown:r,mdUp:i,smDown:o,smUp:l,xlDown:s,xlUp:c,xsDown:m,xsUp:p},g)):(0,f.jsx)(M,(0,d.A)({lgDown:n,lgUp:a,mdDown:r,mdUp:i,smDown:o,smUp:l,xlDown:s,xlUp:c,xsDown:m,xsUp:p},g))},j=n(90815),N=n(14073),R=n(46525),T=n(2288),B=n(32389),P=n(67009),L=n(3950),O=n(749);const G=e=>{const{t:t}=(0,B.useTranslation)(),n=[t("appBanner.step_1"),t("appBanner.step_2"),t("appBanner.step_3"),t("appBanner.step_4")];return r.createElement(c.A,{component:"section",bgcolor:"white"},r.createElement(m.A,{maxWidth:"lg",sx:{display:"flex",py:"3em",px:"1em",gap:6,justifyContent:"center"}},r.createElement(D,{mdDown:!0},r.createElement(c.A,{component:"figure",sx:{flex:1},maxHeight:"680px",maxWidth:"329px"},r.createElement(R.A,{fluid:e.image}))),r.createElement(j.A,{spacing:2,sx:{flex:1},px:4,maxWidth:"700px"},r.createElement(N.A,{variant:"h2",color:"#3F2B56",fontFamily:"Gotham-Medium",fontSize:"32px",align:"left"},t("appBanner.title")),r.createElement(N.A,{variant:"body1",color:"#3C3C3B",fontSize:"16px",lineHeight:"19.2px",fontFamily:"Gotham-Book",textAlign:"left"},t("appBanner.description")),r.createElement(j.A,{spacing:3,py:3},n.map(((e,t)=>r.createElement(c.A,{display:"flex",key:t,alignItems:"center",fontFamily:"Gotham-Medium",gap:2},r.createElement(c.A,{display:"flex",alignItems:"center",justifyContent:"center",width:"40px",height:"40px",minWidth:"40px",minHeight:"40px",bgcolor:"#EF60A3",borderRadius:"50%"},r.createElement(N.A,{color:"white",fontSize:"16px"},t+1)),r.createElement(N.A,{key:t,variant:"body1",color:"#3C3C3B",fontSize:"18px",lineHeight:"19.2px",fontFamily:"Gotham-Medium",textAlign:"left"},e))))),r.createElement(j.A,{spacing:2,pt:3,bgcolor:"#F3F2F5",py:2,px:3},r.createElement(N.A,{variant:"body1",color:"#262423",fontSize:"22px",fontFamily:"Gotham-Bold",textAlign:"left"},t("appBanner.download")),r.createElement(j.A,{direction:"row",gap:"16px",flexWrap:"wrap"},r.createElement(c.A,{bgcolor:"#3F2B56",borderRadius:"8px",minWidth:"150px"},r.createElement(P.RO,{fullWidth:!0},r.createElement(L.A,null),r.createElement("a",{href:"https://play.google.com/store/apps/details?id=com.crossborderxpress.app&hl=es_419&gl=US"},t("footer.available_in"),r.createElement("br",null),r.createElement("strong",null,t("footer.google_play"))))),r.createElement(c.A,{bgcolor:"#3F2B56",borderRadius:"8px",minWidth:"150px"},r.createElement(P.RO,{fullWidth:!0},r.createElement(O.A,null),r.createElement("a",{href:"https://apps.apple.com/us/app/cross-border-xpress/id1528607079"},t("footer.available_in"),r.createElement("br",null),r.createElement("strong",null,t("footer.app_store"))))))))))};var W=n(8239),U=n(3541),q=n(60538);function V(e){return(0,S.Ay)("MuiCard",e)}(0,C.A)("MuiCard",["root"]);const Q=["className","raised"],X=(0,k.Ay)(q.A,{name:"MuiCard",slot:"Root",overridesResolver:(e,t)=>t.root})((()=>({overflow:"hidden"})));var K=r.forwardRef((function(e,t){const n=(0,U.A)({props:e,name:"MuiCard"}),{className:a,raised:r=!1}=n,i=(0,u.A)(n,Q),o=(0,d.A)({},n,{raised:r}),l=(e=>{const{classes:t}=e;return(0,$.A)({root:["root"]},V,t)})(o);return(0,f.jsx)(X,(0,d.A)({className:(0,w.A)(l.root,a),elevation:r?8:void 0,ref:t,ownerState:o},i))}));function Y(e){return(0,S.Ay)("MuiCardContent",e)}(0,C.A)("MuiCardContent",["root"]);const J=["className","component"],Z=(0,k.Ay)("div",{name:"MuiCardContent",slot:"Root",overridesResolver:(e,t)=>t.root})((()=>({padding:16,"&:last-child":{paddingBottom:24}})));var ee=r.forwardRef((function(e,t){const n=(0,U.A)({props:e,name:"MuiCardContent"}),{className:a,component:r="div"}=n,i=(0,u.A)(n,J),o=(0,d.A)({},n,{component:r}),l=(e=>{const{classes:t}=e;return(0,$.A)({root:["root"]},Y,t)})(o);return(0,f.jsx)(Z,(0,d.A)({as:r,className:(0,w.A)(l.root,a),ownerState:o,ref:t},i))})),te=n(14745);const ne=e=>r.createElement(K,{sx:{maxWidth:560,p:"16px",width:"100%",boxShadow:"none",border:"none",mx:"auto"}},r.createElement(c.A,{borderRadius:"12px",overflow:"hidden"},r.createElement(R.A,{fluid:e.backgroundImage,imgStyle:{objectPosition:`${e.backgroundAlignment} center`},alt:e.alt})),r.createElement(ee,null,r.createElement(N.A,{variant:"h5",fontFamily:"Gotham-Medium",fontSize:"24px",color:"primary"},e.title),r.createElement(N.A,{variant:"body2",fontSize:"16px",mt:"1em"},r.createElement(te.A,{content:e.htmlDescription||e.description})))),ae=e=>{let{items:t}=e;return r.createElement(c.A,{component:"section",py:"24px"},r.createElement(m.A,{maxWidth:"lg"},r.createElement(W.Ay,{container:!0,spacing:2},t.map(((e,t)=>r.createElement(W.Ay,{item:!0,xs:12,md:6,key:t,sx:{padding:"0 !important"}},r.createElement(c.A,{sx:{display:"flex",justifyContent:"center"}},r.createElement(ne,e))))))))};function re(e){let{innerHtml:t,...n}=e;return r.createElement(c.A,Object.assign({},n,{dangerouslySetInnerHTML:{__html:t}}))}function ie(e){return r.createElement(K,{sx:{width:"100%",boxShadow:"none",border:"none",mx:"auto",backgroundColor:"#F3F2F5",borderRadius:1.75}},r.createElement(ee,null,r.createElement(c.A,{display:"flex",justifyContent:"center",p:{xs:0,lg:6},overflow:"hidden"},r.createElement("img",{src:e.backgroundImage.src,style:{objectFit:"cover"}})),r.createElement(N.A,{color:"#272031",fontFamily:"Gotham-Bold",fontSize:32,mt:3,mb:1.5,textAlign:"center"},e.title),r.createElement(N.A,{color:"#272031",fontFamily:"Gotham-Book",fontSize:16,textAlign:"center"},r.createElement(re,{component:"span",innerHtml:e.description}))))}function oe(e){return r.createElement(K,{sx:{width:"100%",boxShadow:"none",border:"none",mx:"auto",backgroundColor:"transparent"}},r.createElement(c.A,{borderRadius:"12px",overflow:"hidden"},r.createElement("img",{src:e.backgroundImage.src,style:{width:"100%",height:254,objectFit:"cover"}})),r.createElement(ee,null,e.title?r.createElement(N.A,{fontFamily:"Gotham-Bold",fontSize:20,mt:1,mb:.5},r.createElement(re,{component:"span",innerHtml:e.title})):null,r.createElement(N.A,{fontFamily:"Gotham-Book",fontSize:14,mt:"1em",sx:{"& ul":{pl:4},"& p":{mb:0}}},r.createElement(re,{component:"span",innerHtml:e.description}))))}function le(e){var t,n;const a=Math.min(e.items.length,3),i=e.items.length>=3;return r.createElement(c.A,{component:"section",bgcolor:e.backgroundColor,py:{xs:5,md:12.5}},r.createElement(c.A,{className:"container",px:{xs:3,md:1}},r.createElement(j.A,{textAlign:"center",mb:6},e.title?r.createElement(N.A,{color:null!==(t=e.titleColor)&&void 0!==t?t:"primary.light",fontFamily:"Gotham-Medium",fontSize:16,mb:1.5},e.title):null,r.createElement(N.A,{color:null!==(n=e.subtitleColor)&&void 0!==n?n:"primary.main",fontFamily:"Gotham-Medium",fontSize:32},e.subtitle),e.description?r.createElement(N.A,{my:4,fontSize:{xs:16,md:20},textAlign:"center",sx:{"& p":{mb:0}}},r.createElement(re,{component:"span",innerHtml:e.description})):null),r.createElement(c.A,{display:"grid",gridTemplateColumns:{xs:"1fr",lg:i?"repeat(auto-fill, minmax(332px, 1fr))":`repeat(${a}, 560px)`,xl:`repeat(${a}, 1fr)`},justifyContent:i?void 0:"center",gap:5},e.items.map(((t,n)=>"contained"===e.variant?r.createElement(ie,Object.assign({key:n},t)):r.createElement(oe,Object.assign({key:n},t)))))))}const se=e=>{var t;return r.createElement(K,{sx:{display:"flex",flexDirection:"row",gap:2,maxWidth:{xs:"100%",sm:"fit-content",md:360},width:"100%",height:"fit-content",boxShadow:"none",border:"none",mx:"auto"}},r.createElement(c.A,{flexShrink:1,minWidth:{xs:188,md:104},maxWidth:{xs:188,md:104},borderRadius:"0px 0px"},r.createElement("img",{src:e.backgroundImage.src,style:{width:"100%",height:"100%",objectFit:"cover"},alt:null!==(t=e.alt)&&void 0!==t?t:""})),r.createElement(ee,{sx:{display:"flex",alignItems:"center",px:1,py:2,maxWidth:"247px","&.MuiCardContent-root:last-child":{pb:2}}},r.createElement(c.A,null,r.createElement(N.A,{variant:"body2",fontSize:"14px",mb:0,sx:{"& p":{m:0,mb:0}}},r.createElement(te.A,{content:e.description})),e.disclaimer?r.createElement(N.A,{color:"#272031",fontSize:12,fontFamily:"Gotham-Light",mt:2},e.disclaimer):null)))},ce=e=>r.createElement(c.A,{flex:1,maxWidth:{xs:"fit-content",sm:"min-content"}},r.createElement(K,{sx:{boxShadow:"none",border:"none",width:{xs:"100%",sm:200},height:{xs:"100%",md:"fit-content"},p:0}},r.createElement(ee,{sx:{p:0,alignItems:"center",textAlign:"center","&.MuiCardContent-root:last-child":{pb:0}}},r.createElement(j.A,{alignItems:"center"},r.createElement(c.A,{width:"100%",height:{xs:104,sm:138},borderRadius:"12px 12px 12px 12px",flexShrink:0},r.createElement(R.A,{fluid:e.backgroundImage,imgStyle:{width:"100%",height:"100%",objectFit:"cover",overflow:"hidden"},alt:e.alt})),r.createElement(N.A,{variant:"body2",fontSize:14,textAlign:"left",mb:0,px:2,py:{xs:2,md:4}},r.createElement(te.A,{content:e.description}))))),e.disclaimer?r.createElement(N.A,{color:"#272031",fontSize:12,fontFamily:"Gotham-Light",mt:1.25,textAlign:"center",px:2},e.disclaimer):null),me=e=>{const t=(0,x.A)((e=>e.breakpoints.down("md")));return r.createElement(c.A,{component:"section",position:"relative",bgcolor:"#F3F2F5"},r.createElement(c.A,{width:"100%",display:"flex",flexDirection:"column",p:{xs:4,sm:10},alignItems:"center",maxWidth:"xl",mx:"auto"},r.createElement(N.A,{variant:"h2",color:"#272031",fontFamily:"Gotham-Bold",textAlign:"center",fontSize:30,mb:{xs:5,md:8}},r.createElement(te.A,{content:e.title})),r.createElement(c.A,{width:"100%",display:{xs:"grid",md:"flex"},gridTemplateColumns:"1fr",flexWrap:"wrap",flexDirection:"row",gap:{xs:2.5,md:e.items.length>4?4:8},py:{xs:.5,md:3},mx:"auto",justifyContent:"center",height:"fit-content"},e.items.map(((e,n)=>e.length>1?r.createElement(j.A,{key:n,direction:{xs:"row",md:"column"},justifyContent:{xs:"center",md:"flex-start"},spacing:{xs:2.5,md:6}},e.map((e=>t?r.createElement(ce,Object.assign({key:e.description},e)):r.createElement(se,Object.assign({key:e.description},e))))):t?r.createElement(se,Object.assign({key:e[0].description},e[0])):r.createElement(ce,Object.assign({key:e[0].description},e[0])))))))};var de=n(86990),ue=n(11641),pe=n(77037);const ge=e=>{var t,n;return null!==(t=null===(n=e.match(/embed\/([^?]+)/))||void 0===n?void 0:n[1])&&void 0!==t?t:""};function he(e){let{url:t,playButtonStyle:n}=e;const{0:a,1:i}=(0,r.useState)(!1),{0:o,1:l}=(0,r.useState)(!1),s=`url(https://img.youtube.com/vi/${ge(t)}/maxresdefault.jpg)`;return r.createElement(r.Fragment,null,r.createElement(j.A,{position:"relative",width:"100%",height:"100%",justifyContent:"center",sx:{aspectRatio:{xs:"16/9",md:"unset"},backgroundImage:s,backgroundSize:"cover",backgroundPosition:"center"}},!a&&r.createElement(ue.A,{sx:{position:"absolute",left:"50%",transform:"translateX(-50%)",...n},onClick:()=>i(!0)},r.createElement("img",{src:"/images/cbx_video_button.svg",alt:"CBX Video Button",width:80,height:80}))),r.createElement(pe.A,{open:a,maxWidth:"md",fullWidth:!0,onClose:()=>{i(!1),l(!1)}},r.createElement(c.A,{position:"relative",sx:{aspectRatio:"16/9"}},r.createElement(c.A,{component:"iframe",src:a?`${t}&autoplay=1`:"",title:"YouTube video player",frameBorder:"0",allow:"accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share",referrerPolicy:"strict-origin-when-cross-origin",allowFullScreen:!0,width:"100%",height:"100%",position:"absolute",top:0,left:0,sx:{display:"block",visibility:o?"visible":"hidden"},onLoad:()=>l(!0)}))))}const xe=()=>r.createElement(D,{mdUp:!0},r.createElement(c.A,{component:"figure",position:"absolute",top:0,left:0,zIndex:10,width:"100vw",bgcolor:"white",sx:{clipPath:"polygon(100% 0, 100% 50px, 0 100px, 0 50px)"},height:"100px"}),r.createElement(c.A,{component:"figure",position:"absolute",top:49,left:0,zIndex:10,width:"100vw",bgcolor:"#EF60A3",sx:{clipPath:"polygon(100% 0, 100% 50px, 0 100px, 0 50px)"},height:"100px"})),fe=()=>r.createElement(D,{mdDown:!0},r.createElement(c.A,{component:"figure",position:"absolute",top:0,left:0,zIndex:1,bgcolor:"white",sx:{clipPath:"polygon(70% 0, 100% 0, 30% 100%, 0 100%)"},height:"344px",width:"220px"}),r.createElement(c.A,{component:"figure",position:"absolute",top:0,left:65,zIndex:10,bgcolor:"#EF60A3",sx:{clipPath:"polygon(70% 0, 100% 0, 30% 100%, 0 100%)"},height:"344px",width:"220px"}));function ve(e){var t;return r.createElement(j.A,{component:"section",direction:"row",alignItems:"center",height:{xs:"auto",md:"344px"},flexWrap:"wrap",bgcolor:"#3F2B56",overflow:"hidden",sx:{backgroundImage:"url(/images/Hero/deco.svg)",backgroundRepeat:"repeat",backgroundPosition:"center"}},r.createElement(j.A,{direction:"row",justifyContent:"flex-end",width:{xs:"100%",md:"50%"},p:4,pl:"10%"},r.createElement(j.A,{spacing:3,maxWidth:"800px"},r.createElement(N.A,{variant:"h1",color:"white",fontFamily:"Gotham-Bold",fontSize:"32px"},r.createElement(te.A,{content:e.title})),r.createElement(N.A,{variant:"subtitle1",color:"white",fontSize:{xs:"16px",lg:"24px"},lineHeight:"28px",fontFamily:"Gotham-Light"},e.description),e.urlCall&&r.createElement(de.A,{id:null!==(t=e.ctaId)&&void 0!==t?t:e.label,href:e.urlCall,variant:"contained",color:"primary",size:"large",sx:{width:{xs:"100%",sm:"200px"}}},e.textCall))),r.createElement(j.A,{width:{xs:"100%",md:"50%"},position:"relative",height:"100%"},r.createElement(fe,null),r.createElement(xe,null),r.createElement(c.A,{component:"figure",sx:{clipPath:{xs:"polygon(0 100px, 100% 0, 100% 100%, 0 100%)",md:"polygon(160px 0%, 100% 0%, 100% 100%, 0% 100%)"}},height:"100%",pt:{xs:"95px",md:0},margin:0},e.videoUrl?r.createElement(j.A,{height:{xs:360,md:void 0}},r.createElement(he,{url:e.videoUrl,playButtonStyle:{left:{xs:"50%",md:"60%"},transform:{xs:"translateX(-50%)",md:"translateX(-60%)"}}})):e.fluid&&r.createElement(R.A,{fluid:e.fluid}))))}function Ae(e){let{containerId:t,label:n,title:a,description:i,subtitle:o,ctaId:l,textCall:s,urlCall:m,bottomText:d,fluid:u,mobileImage:p={src:""},showMobileImage:g=!1,imageWidth:h,children:x,background:f,height:v="fit-content"}=e;return r.createElement(c.A,{id:t,component:"section",position:"relative",height:"viewport"===v?{xs:"fit-content",lg:"calc(100vh - 72px)"}:"fit-content",overflow:"hidden",sx:{background:f}},r.createElement(c.A,{position:"absolute",top:0,right:0,display:{xs:"none",lg:"block"},width:{xs:"100%",lg:h},height:"100%",sx:{clipPath:{xs:"none",lg:"polygon(24% 0%, 100% 0%, 100% 100%, 0% 100%)"},backgroundColor:"#e0e0e0"}},r.createElement("img",{src:u.src,alt:"",style:{width:"100%",height:"100%",objectFit:"cover"}})),r.createElement(c.A,{position:"relative",zIndex:10,display:"flex",alignItems:"center",width:{xs:"100%",lg:"50%"},height:"100%",py:{xs:6,lg:"viewport"===v?0:6},pl:{xs:"40px",md:"148px"},pr:{xs:"40px",md:"148px",lg:0},minHeight:{lg:"viewport"===v?void 0:480}},r.createElement(j.A,{sx:{"& > img":{display:{xs:"block",lg:"none"}}}},g&&r.createElement("img",{src:p.src,alt:"",style:{width:"100%",borderRadius:16,objectFit:"cover",marginBottom:24}}),r.createElement(N.A,{variant:"h1",color:"white",fontFamily:"Gotham-Medium",fontSize:{xs:32,lg:40}},r.createElement(re,{innerHtml:a})),o?r.createElement(N.A,{variant:"h2",color:"white",fontFamily:"Gotham-Light",fontSize:{xs:24,lg:32},mt:0},r.createElement(re,{innerHtml:o})):null,i?r.createElement(N.A,{variant:"body1",color:"white",fontSize:{xs:14,lg:18},fontFamily:"Gotham-Book",mt:3},r.createElement(re,{innerHtml:i})):null,!!x&&r.createElement(re,{innerHtml:x}),r.createElement(j.A,{width:"100%",mt:4},!!m&&!!s&&r.createElement(de.A,{id:null!=l?l:n,href:m,variant:"contained",size:"large",fullWidth:!0,sx:{maxWidth:"100%",textAlign:"center","&.MuiButton-contained.MuiButton-sizeLarge":{height:{xs:s.length>28?"max-content":44,sm:44},px:5.25,fontFamily:"Gotham-Bold",fontSize:17,backgroundColor:"#FF3094",borderRadius:3}}},s),d?r.createElement(N.A,{align:"center",color:"white",fontSize:"16px",fontFamily:"Gotham-Book",mt:2.5},d):null))))}var ye=n(37962);function be(e){let{label:t,containerId:n,title:a,subtitle:i,ctaId:o,textCall:l,urlCall:s,multimediaContent:m=""}=e;const d=(0,ye.a)();return r.createElement(j.A,{id:n,component:"section",direction:{xs:"column",lg:"row"},position:"relative",alignItems:{xs:"normal",lg:"center"},gap:{xs:5,lg:12},height:{xs:"fit-content",lg:"calc(100vh - 72px)"},py:{xs:5,lg:0},px:{xs:"40px",md:"148px"},overflow:"hidden"},r.createElement(c.A,{flex:1},r.createElement(N.A,{variant:"h1",color:"#272031",fontFamily:"Gotham-Bold",fontSize:42},r.createElement(re,{innerHtml:a})),i?r.createElement(N.A,{variant:"h2",color:"#272031",fontFamily:"Gotham-Medium",fontSize:20,mt:4},r.createElement(re,{innerHtml:i})):null,!d&&s&&r.createElement(de.A,{id:null!=o?o:t,href:s,variant:"contained",size:"large",sx:{width:"max-content",mt:4,px:5.25,"&.MuiButton-contained.MuiButton-sizeLarge":{px:5.25}}},l)),r.createElement(c.A,{flex:1},r.createElement(re,{innerHtml:m}),d&&s&&r.createElement(de.A,{id:null!=o?o:t,href:s,variant:"contained",size:"large",sx:{width:"100%",mt:4,px:5.25,"&.MuiButton-contained.MuiButton-sizeLarge":{px:5.25}}},l)))}function Ee(e){let{containerId:t,label:n,height:a="viewport",title:i,subtitle:o,description:l,fluid:s,ctaId:m,ctaVariant:d="primary",textCall:u,urlCall:p,bottomText:g,linearGradient:h}=e;return r.createElement(c.A,{id:t,component:"section",position:"relative",height:"viewport"===a?{xs:"fit-content",lg:"calc(100vh - 72px)"}:"fit-content",overflow:"hidden"},r.createElement(c.A,{position:"absolute",top:0,zIndex:10,height:"100%",width:"100%"},r.createElement("img",{src:s.src,alt:"",style:{width:"100%",height:"100%",objectFit:"cover",objectPosition:"right center"}})),r.createElement(c.A,{position:"absolute",top:0,zIndex:20,width:"100%",height:"100%",sx:{background:h}}),r.createElement(c.A,{position:"relative",zIndex:30,display:"flex",alignItems:"center",width:"100%",height:"100%",py:"viewport"===a?{xs:12,lg:0}:6,px:{xs:"40px",md:"148px"}},r.createElement(j.A,{maxWidth:800},r.createElement(N.A,{variant:"h1",color:"white",fontFamily:"Gotham-Bold",fontSize:40},r.createElement(re,{innerHtml:i})),o?r.createElement(N.A,{variant:"h2",color:"white",fontFamily:"Gotham-Light",fontSize:32,mt:0},r.createElement(re,{innerHtml:o})):null,l?r.createElement(N.A,{variant:"subtitle1",color:"white",fontSize:{xs:14,lg:20},fontFamily:"Gotham-Medium",mt:o?4:2},l):null,r.createElement(j.A,{width:{xs:"100%",md:"min-content"},mt:4},!!p&&!!u&&r.createElement(de.A,{id:null!=m?m:n,href:p,variant:"contained",size:"large",sx:{width:{xs:"100%",md:"max-content"},maxWidth:"100%",px:5.25,textAlign:"center","&.MuiButton-contained.MuiButton-sizeLarge":{px:5.25,..."alternative"===d?{height:{xs:u.length>28?"max-content":44,sm:44},fontFamily:"Gotham-Bold",fontSize:17,backgroundColor:"#FF3094",borderRadius:3}:{}}}},u),g?r.createElement(N.A,{align:"center",color:"white",fontSize:"16px",fontFamily:"Gotham-Book",mt:2.5},g):null))))}function we(e){return(e=>"multimediaContent"in e&&!!e.multimediaContent)(e)?r.createElement(be,e):(e=>"diagonal"===e.variant)(e)?r.createElement(Ae,e):r.createElement(Ee,e)}var $e=n(40961),_e=n(24794),ke=n(48875);function Ce(e,t){const n=(0,r.useRef)(null),{0:a,1:i}=(0,r.useState)(new Map),o=(0,r.useMemo)((()=>0===a.size||Array.from(a.values()).some(Boolean)),[a]);return(0,r.useEffect)((()=>{const n=function(e){return"ref"in e?e.ref.current?[e.ref.current]:[]:(Array.isArray(e.selector)?e.selector:[e.selector]).map((e=>document.querySelector(e))).filter((e=>null!==e))}(e);if(!n.length)return;const a=new IntersectionObserver((e=>{i((t=>{const n=new Map(t);return e.forEach((e=>n.set(e.target,e.isIntersecting))),n}))}),t);return n.forEach((e=>a.observe(e))),()=>a.disconnect()}),[]),{ref:n,isIntersecting:o}}function Se(e){let{children:t,ctaText:n,ctaUrl:a,triggerSelector:i}=e;const o=(0,r.useMemo)((()=>({selector:null!=i?i:"body"})),[i]),{isIntersecting:l}=Ce(o),s=!!i&&!l,m=(0,r.useMemo)((()=>r.createElement(j.A,{direction:{xs:"column",md:"row"},justifyContent:"space-between",alignItems:"center",gap:4,bgcolor:"primary.main",px:{xs:4,md:8},py:4,mb:4,borderRadius:3,sx:{"& > a":{width:{xs:"100%",md:"fit-content"}}}},r.createElement(N.A,{color:"white",fontFamily:"Gotham-Book",fontSize:{xs:20,md:24},sx:{"& p":{mb:0}},dangerouslySetInnerHTML:{__html:t}}),r.createElement(_e.Link,{to:a},r.createElement(de.A,{size:"large",variant:"contained",fullWidth:!0,sx:{textWrap:"nowrap"}},n)))),[t,n,a]);var d;return s?r.createElement(r.Fragment,null,r.createElement(c.A,{"aria-hidden":!0,mb:4,sx:{display:"none",visibility:"hidden"}},m),(0,$e.createPortal)(r.createElement(c.A,{className:"container",sx:{position:"sticky",bottom:32,left:0,right:0,zIndex:998}},r.createElement(ke.A,{in:!0,direction:"up"},r.createElement(c.A,null,m))),null!==(d=document.querySelector("main"))&&void 0!==d?d:document.body)):r.createElement(c.A,{className:"container",px:{xs:3,md:1},mb:4},m)}function Fe(e){let{title:t,subtitle:n,children:a,embedUrl:i}=e;return r.createElement(c.A,{component:"section",py:{xs:5,md:12.5}},r.createElement(c.A,{className:"container",px:{xs:3,md:1}},r.createElement(j.A,{textAlign:"center",mb:6},t&&r.createElement(N.A,{color:"primary.light",fontFamily:"Gotham-Medium",fontSize:16,mb:1.5},t),n&&r.createElement(N.A,{variant:"h2",color:"primary",fontFamily:"Gotham-Medium",fontSize:32},n)),r.createElement(c.A,{display:"flex",flexDirection:{xs:"column",md:"row"},gap:5,alignItems:"stretch"},i&&r.createElement(c.A,{flex:"0 0 45%",sx:{alignSelf:"stretch"}},r.createElement(he,{url:i})),a&&r.createElement(re,{flex:1,innerHtml:a}))))}var ze=n(97896),Ie=n(51996),Me=n(89128);function He(e){var t,n;let{title:a,subtitle:i,disclaimer:o}=e;const{t:l}=(0,B.useTranslation)(),{location:s}=(0,Me.A)(),{ticketsConfig:d}=(0,Ie.dT)();return r.createElement(c.A,{bgcolor:"#F3F2F5",py:6},r.createElement(m.A,{maxWidth:"lg"},r.createElement(j.A,{spacing:5},r.createElement(j.A,{textAlign:"center",mb:6},r.createElement(N.A,{color:"primary.light",fontFamily:"Gotham-Medium",fontSize:16,mb:1.5},a),r.createElement(N.A,{color:"primary",fontFamily:"Gotham-Medium",fontSize:32},i)),r.createElement(j.A,{direction:{xs:"column",md:"row"},alignItems:"center",gap:2,mx:"auto"},r.createElement(c.A,{width:"368px",height:"643px"},r.createElement(ze.Y,{type:null==s?void 0:s.documentation[0],widgetView:!0})),r.createElement(D,{mdUp:!0},r.createElement(c.A,{width:"368px"},r.createElement(N.A,{variant:"body1",color:"#333334",fontSize:"20px",textAlign:"left",lineHeight:"24px",fontFamily:"Gotham-Bold"},l("requiredDocumentation.forOtherCitizenships")))),r.createElement(c.A,{width:"368px",height:"643px"},r.createElement(ze.Y,{type:null==s?void 0:s.documentation[1],widgetView:!0,fmmEnabled:null===(t=d.features)||void 0===t?void 0:t.fmmEnabled})),r.createElement(c.A,{width:"368px",height:"643px"},r.createElement(ze.Y,{type:null==s?void 0:s.documentation[2],widgetView:!0,fmmEnabled:null===(n=d.features)||void 0===n?void 0:n.fmmEnabled}))),o?r.createElement(N.A,{variant:"body1",color:"#333334",fontSize:"16px",textAlign:"left",lineHeight:"20px"},o):null)))}const De=e=>r.createElement(j.A,{gap:2,alignItems:"flex-start",justifyContent:"center",textAlign:"center"},r.createElement(N.A,{variant:"h2",color:"#3F2B56",fontFamily:"Gotham-Medium",fontSize:"32px",align:"left"},e.title),r.createElement(c.A,{color:"#302F2F",fontSize:"16px",lineHeight:"19.2px",fontFamily:"Gotham-Book",textAlign:"left"},r.createElement(te.A,{content:e.description}))),je=e=>r.createElement(c.A,{display:"flex",flexWrap:"wrap",gap:2},r.createElement(c.A,{display:"flex",alignItems:"center",width:{xs:"100%",md:"calc(50% - 8px)"},p:1},r.createElement(N.A,{variant:"h2",color:"#3F2B56",fontFamily:"Gotham-Medium",fontSize:"32px",align:"left",sx:{"& p":{mb:0}}},r.createElement(re,{component:"span",innerHtml:e.title}))),r.createElement(c.A,{width:{xs:"100%",md:"calc(50% - 8px)"},p:1},r.createElement(c.A,{mx:"auto",color:"#302F2F",fontSize:"16px",lineHeight:"19.2px",fontFamily:"Gotham-Book",textAlign:"left"},r.createElement(re,{component:"span",innerHtml:e.description}))));var Ne=function(e){return e[e.COLUMN=1]="COLUMN",e[e.SERVICE=2]="SERVICE",e}(Ne||{});function Re(e){return r.createElement(c.A,{id:e.containerId,component:"section",display:"flex",alignItems:"center",justifyContent:"center",minHeight:{xs:"auto",md:e.layout===Ne.SERVICE?"214px":"356px"},bgcolor:"#F3F2F5",flexWrap:"wrap",overflow:"hidden",position:"relative"},r.createElement(c.A,{component:"figure",width:"85px",height:"100px",bgcolor:"#EC3B96",position:"absolute",margin:0,bottom:0,left:0,zIndex:1,sx:{clipPath:"polygon(0 0, 0% 100%, 100% 100%)"}}),r.createElement(c.A,{component:"figure",width:"85px",height:"100px",bgcolor:"#7064AE",position:"absolute",margin:0,top:0,right:0,zIndex:1,sx:{clipPath:"polygon(100% 0, 0 0, 100% 100%)"}}),r.createElement(m.A,{maxWidth:"lg",sx:{mx:{xs:2,md:"85px"},py:{xs:"100px",md:2}}},(()=>{switch(e.layout){case Ne.COLUMN:return r.createElement(De,{title:e.title,description:e.description});case Ne.SERVICE:return r.createElement(je,{title:e.title,description:e.description});default:return r.createElement(De,{title:e.title,description:e.description})}})()))}const Te=e=>{let{title:t,items:n,disclaimer:a,backgroundColor:i}=e;return r.createElement(c.A,{component:"section",bgcolor:i,py:{xs:5,md:12.5}},r.createElement(c.A,{className:"container",px:{xs:3,md:1}},r.createElement(W.Ay,{container:!0,spacing:"6px",justifyContent:"center",color:"black"},r.createElement(W.Ay,{item:!0,xs:3}),r.createElement(W.Ay,{item:!0,xs:9},r.createElement(c.A,{minHeight:"50px",bgcolor:"#272031",width:"100%",height:"100%",sx:{borderTopLeftRadius:"14px",borderTopRightRadius:"14px"},display:"flex",alignItems:"center",justifyContent:"center",px:3},r.createElement(N.A,{color:"white",fontSize:20,fontFamily:"Gotham-Bold",m:0,p:0},r.createElement(te.A,{content:t})))),n.map(((e,t)=>{const a=0===t,i=t===n.length-1;return r.createElement(r.Fragment,{key:t},r.createElement(W.Ay,{item:!0,xs:3,key:t,minHeight:"50px"},r.createElement(c.A,{width:"100%",height:"100%",bgcolor:"#F3F2F5",display:"flex",alignItems:"center",justifyContent:"center",px:3,sx:{borderTopLeftRadius:a?"14px":"0",borderBottomLeftRadius:i?"14px":"0"}},r.createElement(N.A,{color:"#272031",fontSize:"14px",p:0,mb:0,fontFamily:"Gotham-Medium",sx:{"& p":{mb:0}}},r.createElement(te.A,{content:e.title})))),r.createElement(W.Ay,{item:!0,xs:9,key:t},r.createElement(c.A,{width:"100%",height:"100%",bgcolor:"#F3F2F5",display:"flex",alignItems:"center",justifyContent:"center",minHeight:"50px",px:3,sx:{borderBottomRightRadius:i?"14px":"0"}},r.createElement(N.A,{color:"#232529",fontSize:"14px",p:0,mb:0,fontFamily:"Gotham-Book",sx:{"& p":{mb:0}}},r.createElement(te.A,{content:e.description})))))}))),a?r.createElement(N.A,{color:"#B1B1B2",fontSize:14,fontFamily:"Gotham-Book",mt:2,textAlign:"center"},a):null))},Be=e=>{let{title:t,description:n}=e;return r.createElement(m.A,{maxWidth:"lg",sx:{py:3}},r.createElement(j.A,{spacing:3},r.createElement(N.A,{variant:"h2",color:"#3F2B56",fontFamily:"Gotham-Medium",fontSize:"32px",align:"left"},t),r.createElement(N.A,{variant:"body1",color:"#302F2F",fontSize:"16px",textAlign:"left",lineHeight:"20px",mt:2},r.createElement(te.A,{content:n}))))},Pe={1:'\n      "img1"\n    ',2:'\n    "img1"\n    "img2"\n  ',3:'\n    "img1 img1 img2 img2"\n    "img3 img3 img3 img3"\n  ',4:'\n    "img1 img1 img2 img2"\n    "img3 img3 img4 img4"\n  ',5:'\n    "img1 img1 img2 img2"\n    "img3 img3 img3 img3"\n    "img4 img4 img5 img5"\n  ',6:'\n    "img1 img1 img2 img2"\n    "img3 img3 img4 img4"\n    "img5 img5 img6 img6"\n  '},Le={1:"repeat(1, 1fr)",2:"repeat(1, 1fr)",3:"repeat(4, 1fr)",4:"repeat(4, 1fr)",5:"repeat(4, 1fr)",6:"repeat(4, 1fr)"},Oe={1:"repeat(1, 420px)",2:"repeat(2, 210px)",3:"repeat(2, 210px)",4:"repeat(2, 210px)",5:"repeat(2, 140px)",6:"repeat(3, 140px)"},Ge={top:"flex-start",center:"center",bottom:"flex-end"};function We(e){var t,n,a,i,o,l;let{label:s,variant:m="primary",children:d,direction:u="left",title:p,subtitle:g,description:h,images:f,disclaimer:v,cta:A={},backgroundColor:y,contentAlignment:b="top",containerId:E}=e;const w=(0,x.A)((e=>e.breakpoints.down("md"))),$="primary"===m,_=null!==(t=null==f?void 0:f.length)&&void 0!==t?t:1,k=!!A.text&&!!A.url,C=null!==(n=null==A?void 0:A.position)&&void 0!==n?n:"bottom";return r.createElement(c.A,{id:E,component:"section",bgcolor:y,py:{xs:5,md:$?18.5:8}},r.createElement(j.A,{className:"container",flexDirection:{xs:"column-reverse",md:"left"===u?"row-reverse":"row"},alignItems:$?"flex-start":"stretch",gap:{xs:4,md:10},px:{xs:3,md:1}},r.createElement(j.A,{flex:"1 1 0"},r.createElement(c.A,{position:{xs:"static",md:"relative"},flex:1,display:"grid",gridTemplateColumns:{xs:Le[1],md:Le[_]},gridTemplateRows:{xs:void 0,md:_>1?Oe[_]:void 0},gridTemplateAreas:{xs:void 0,md:Pe[_]},gap:2,width:"100%",sx:{"& img":{width:{xs:"100%",sm:"70%",md:"100%"},height:{xs:void 0,md:_>1?"100%":$?void 0:"100%"},aspectRatio:{xs:$?"1 / 1":void 0,md:void 0},mx:{xs:"auto",md:void 0},position:{xs:"static",md:"absolute"}}}},null==f?void 0:f.map(((e,t)=>r.createElement("img",{key:t,src:e.src,alt:e.alt,style:{gridArea:w?void 0:`img${t+1}`,borderRadius:12,objectFit:"cover"}})))),v?r.createElement(N.A,{color:$?"#B1B1B2":"secondary.main",fontFamily:"Gotham-Book",fontSize:$?14:{xs:14,md:16},mt:2.5},v):null),r.createElement(j.A,{flex:1,alignSelf:Ge[b]},p?r.createElement(N.A,{component:"h2",color:$?"primary.light":"secondary.main",fontFamily:"Gotham-Medium",fontSize:$?16:40,mb:1},$?p.toUpperCase():p):null,g?r.createElement(N.A,{color:$?"primary.main":"secondary.main",fontFamily:$?"Gotham-Medium":"Gotham-Book",fontSize:32,mb:2},g):null,r.createElement(N.A,{mb:4,fontSize:$?14:{xs:16,md:20},sx:{"& p":{mb:0}}},r.createElement(re,{component:"span",innerHtml:h})),k&&"top"===C?r.createElement(Ue,{variant:m,id:s,text:null!==(a=A.text)&&void 0!==a?a:"",url:null!==(i=A.url)&&void 0!==i?i:"",position:"top"}):null,d?r.createElement(re,{innerHtml:d}):null,k&&"bottom"===C?r.createElement(Ue,{variant:m,id:s,text:null!==(o=A.text)&&void 0!==o?o:"",url:null!==(l=A.url)&&void 0!==l?l:"",position:"bottom"}):null)))}function Ue(e){var t;let{variant:n="primary",id:a,text:i,url:o,position:l}=e;return r.createElement(de.A,{id:a,variant:"contained",size:"large",href:o,sx:{width:"100%",mb:"top"===l?5:0,mt:"bottom"===l?2.5:0,"&.MuiButton-contained.MuiButton-sizeLarge":"primary"===n?{}:{height:{xs:(null!==(t=i.length)&&void 0!==t?t:0)>28?"max-content":44,sm:44},px:5.25,fontFamily:"Gotham-Bold",fontSize:17,backgroundColor:"#FF3094",borderRadius:3}}},i)}var qe=n(76081),Ve=n(20561),Qe=(0,Ve.A)((0,f.jsx)("path",{d:"M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"}),"Person");function Xe(e){return(0,S.Ay)("MuiAvatar",e)}(0,C.A)("MuiAvatar",["root","colorDefault","circular","rounded","square","img","fallback"]);var Ke=n(6025);const Ye=["alt","children","className","component","slots","slotProps","imgProps","sizes","src","srcSet","variant"],Je=(0,qe.h)("MuiAvatar"),Ze=(0,k.Ay)("div",{name:"MuiAvatar",slot:"Root",overridesResolver:(e,t)=>{const{ownerState:n}=e;return[t.root,t[n.variant],n.colorDefault&&t.colorDefault]}})((({theme:e})=>({position:"relative",display:"flex",alignItems:"center",justifyContent:"center",flexShrink:0,width:40,height:40,fontFamily:e.typography.fontFamily,fontSize:e.typography.pxToRem(20),lineHeight:1,borderRadius:"50%",overflow:"hidden",userSelect:"none",variants:[{props:{variant:"rounded"},style:{borderRadius:(e.vars||e).shape.borderRadius}},{props:{variant:"square"},style:{borderRadius:0}},{props:{colorDefault:!0},style:(0,d.A)({color:(e.vars||e).palette.background.default},e.vars?{backgroundColor:e.vars.palette.Avatar.defaultBg}:(0,d.A)({backgroundColor:e.palette.grey[400]},e.applyStyles("dark",{backgroundColor:e.palette.grey[600]})))}]}))),et=(0,k.Ay)("img",{name:"MuiAvatar",slot:"Img",overridesResolver:(e,t)=>t.img})({width:"100%",height:"100%",textAlign:"center",objectFit:"cover",color:"transparent",textIndent:1e4}),tt=(0,k.Ay)(Qe,{name:"MuiAvatar",slot:"Fallback",overridesResolver:(e,t)=>t.fallback})({width:"75%",height:"75%"});var nt=r.forwardRef((function(e,t){const n=Je({props:e,name:"MuiAvatar"}),{alt:a,children:i,className:o,component:l="div",slots:s={},slotProps:c={},imgProps:m,sizes:p,src:g,srcSet:h,variant:x="circular"}=n,v=(0,u.A)(n,Ye);let A=null;const y=function({crossOrigin:e,referrerPolicy:t,src:n,srcSet:a}){const[i,o]=r.useState(!1);return r.useEffect((()=>{if(!n&&!a)return;o(!1);let r=!0;const i=new Image;return i.onload=()=>{r&&o("loaded")},i.onerror=()=>{r&&o("error")},i.crossOrigin=e,i.referrerPolicy=t,i.src=n,a&&(i.srcset=a),()=>{r=!1}}),[e,t,n,a]),i}((0,d.A)({},m,{src:g,srcSet:h})),b=g||h,E=b&&"error"!==y,_=(0,d.A)({},n,{colorDefault:!E,component:l,variant:x}),k=(e=>{const{classes:t,variant:n,colorDefault:a}=e,r={root:["root",n,a&&"colorDefault"],img:["img"],fallback:["fallback"]};return(0,$.A)(r,Xe,t)})(_),[C,S]=(0,Ke.A)("img",{className:k.img,elementType:et,externalForwardedProps:{slots:s,slotProps:{img:(0,d.A)({},m,c.img)}},additionalProps:{alt:a,src:g,srcSet:h,sizes:p},ownerState:_});return A=E?(0,f.jsx)(C,(0,d.A)({},S)):i||0===i?i:b&&a?a[0]:(0,f.jsx)(tt,{ownerState:_,className:k.fallback}),(0,f.jsx)(Ze,(0,d.A)({as:l,ownerState:_,className:(0,w.A)(k.root,o),ref:t},v,{children:A}))})),at=n(76937);var rt={border:0,clip:"rect(0 0 0 0)",height:"1px",margin:"-1px",overflow:"hidden",padding:0,position:"absolute",whiteSpace:"nowrap",width:"1px"},it=n(73788),ot=n(1668),lt=n(41159),st=n(30873),ct=n(96852),mt=(0,Ve.A)((0,f.jsx)("path",{d:"M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"}),"Star"),dt=(0,Ve.A)((0,f.jsx)("path",{d:"M22 9.24l-7.19-.62L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21 12 17.27 18.18 21l-1.63-7.03L22 9.24zM12 15.4l-3.76 2.27 1-4.28-3.32-2.88 4.38-.38L12 6.1l1.71 4.04 4.38.38-3.32 2.88 1 4.28L12 15.4z"}),"StarBorder"),ut=n(64438);function pt(e){return(0,S.Ay)("MuiRating",e)}var gt=(0,C.A)("MuiRating",["root","sizeSmall","sizeMedium","sizeLarge","readOnly","disabled","focusVisible","visuallyHidden","pristine","label","labelEmptyValueActive","icon","iconEmpty","iconFilled","iconHover","iconFocus","iconActive","decimal"]);const ht=["value"],xt=["className","defaultValue","disabled","emptyIcon","emptyLabelText","getLabelText","highlightSelectedOnly","icon","IconContainerComponent","max","name","onChange","onChangeActive","onMouseLeave","onMouseMove","precision","readOnly","size","value"];function ft(e,t){if(null==e)return e;const n=Math.round(e/t)*t;return Number(n.toFixed(function(e){const t=e.toString().split(".")[1];return t?t.length:0}(t)))}const vt=(0,k.Ay)("span",{name:"MuiRating",slot:"Root",overridesResolver:(e,t)=>{const{ownerState:n}=e;return[{[`& .${gt.visuallyHidden}`]:t.visuallyHidden},t.root,t[`size${(0,_.A)(n.size)}`],n.readOnly&&t.readOnly]}})((({theme:e,ownerState:t})=>(0,d.A)({display:"inline-flex",position:"relative",fontSize:e.typography.pxToRem(24),color:"#faaf00",cursor:"pointer",textAlign:"left",width:"min-content",WebkitTapHighlightColor:"transparent",[`&.${gt.disabled}`]:{opacity:(e.vars||e).palette.action.disabledOpacity,pointerEvents:"none"},[`&.${gt.focusVisible} .${gt.iconActive}`]:{outline:"1px solid #999"},[`& .${gt.visuallyHidden}`]:rt},"small"===t.size&&{fontSize:e.typography.pxToRem(18)},"large"===t.size&&{fontSize:e.typography.pxToRem(30)},t.readOnly&&{pointerEvents:"none"}))),At=(0,k.Ay)("label",{name:"MuiRating",slot:"Label",overridesResolver:({ownerState:e},t)=>[t.label,e.emptyValueFocused&&t.labelEmptyValueActive]})((({ownerState:e})=>(0,d.A)({cursor:"inherit"},e.emptyValueFocused&&{top:0,bottom:0,position:"absolute",outline:"1px solid #999",width:"100%"}))),yt=(0,k.Ay)("span",{name:"MuiRating",slot:"Icon",overridesResolver:(e,t)=>{const{ownerState:n}=e;return[t.icon,n.iconEmpty&&t.iconEmpty,n.iconFilled&&t.iconFilled,n.iconHover&&t.iconHover,n.iconFocus&&t.iconFocus,n.iconActive&&t.iconActive]}})((({theme:e,ownerState:t})=>(0,d.A)({display:"flex",transition:e.transitions.create("transform",{duration:e.transitions.duration.shortest}),pointerEvents:"none"},t.iconActive&&{transform:"scale(1.2)"},t.iconEmpty&&{color:(e.vars||e).palette.action.disabled}))),bt=(0,k.Ay)("span",{name:"MuiRating",slot:"Decimal",shouldForwardProp:e=>(0,ut.A)(e)&&"iconActive"!==e,overridesResolver:(e,t)=>{const{iconActive:n}=e;return[t.decimal,n&&t.iconActive]}})((({iconActive:e})=>(0,d.A)({position:"relative"},e&&{transform:"scale(1.2)"})));function Et(e){const t=(0,u.A)(e,ht);return(0,f.jsx)("span",(0,d.A)({},t))}function wt(e){const{classes:t,disabled:n,emptyIcon:a,focus:i,getLabelText:o,highlightSelectedOnly:l,hover:s,icon:c,IconContainerComponent:m,isActive:u,itemValue:p,labelProps:g,name:h,onBlur:x,onChange:v,onClick:A,onFocus:y,readOnly:b,ownerState:E,ratingValue:$,ratingValueRounded:_}=e,k=l?p===$:p<=$,C=p<=s,S=p<=i,F=p===_,z=(0,ot.A)(),I=(0,f.jsx)(yt,{as:m,value:p,className:(0,w.A)(t.icon,k?t.iconFilled:t.iconEmpty,C&&t.iconHover,S&&t.iconFocus,u&&t.iconActive),ownerState:(0,d.A)({},E,{iconEmpty:!k,iconFilled:k,iconHover:C,iconFocus:S,iconActive:u}),children:a&&!k?a:c});return b?(0,f.jsx)("span",(0,d.A)({},g,{children:I})):(0,f.jsxs)(r.Fragment,{children:[(0,f.jsxs)(At,(0,d.A)({ownerState:(0,d.A)({},E,{emptyValueFocused:void 0}),htmlFor:z},g,{children:[I,(0,f.jsx)("span",{className:t.visuallyHidden,children:o(p)})]})),(0,f.jsx)("input",{className:t.visuallyHidden,onFocus:y,onBlur:x,onChange:v,onClick:A,disabled:n,value:p,id:z,type:"radio",name:h,checked:F})]})}const $t=(0,f.jsx)(mt,{fontSize:"inherit"}),_t=(0,f.jsx)(dt,{fontSize:"inherit"});function kt(e){return`${e} Star${1!==e?"s":""}`}var Ct=r.forwardRef((function(e,t){const n=(0,U.A)({name:"MuiRating",props:e}),{className:a,defaultValue:i=null,disabled:o=!1,emptyIcon:l=_t,emptyLabelText:s="Empty",getLabelText:c=kt,highlightSelectedOnly:m=!1,icon:p=$t,IconContainerComponent:g=Et,max:h=5,name:x,onChange:v,onChangeActive:A,onMouseLeave:y,onMouseMove:b,precision:E=1,readOnly:k=!1,size:C="medium",value:S}=n,F=(0,u.A)(n,xt),z=(0,ot.A)(x),[I,M]=(0,lt.A)({controlled:S,default:i,name:"Rating"}),H=ft(I,E),D=(0,it.I)(),[{hover:j,focus:N},R]=r.useState({hover:-1,focus:-1});let T=H;-1!==j&&(T=j),-1!==N&&(T=N);const{isFocusVisibleRef:B,onBlur:P,onFocus:L,ref:O}=(0,st.A)(),[G,W]=r.useState(!1),q=r.useRef(),V=(0,ct.A)(O,q,t),Q=e=>{let t=""===e.target.value?null:parseFloat(e.target.value);-1!==j&&(t=j),M(t),v&&v(e,t)},X=e=>{0===e.clientX&&0===e.clientY||(R({hover:-1,focus:-1}),M(null),v&&parseFloat(e.target.value)===H&&v(e,null))},K=e=>{L(e),!0===B.current&&W(!0);const t=parseFloat(e.target.value);R((e=>({hover:e.hover,focus:t})))},Y=e=>{if(-1!==j)return;P(e),!1===B.current&&W(!1);R((e=>({hover:e.hover,focus:-1})))},[J,Z]=r.useState(!1),ee=(0,d.A)({},n,{defaultValue:i,disabled:o,emptyIcon:l,emptyLabelText:s,emptyValueFocused:J,focusVisible:G,getLabelText:c,icon:p,IconContainerComponent:g,max:h,precision:E,readOnly:k,size:C}),te=(e=>{const{classes:t,size:n,readOnly:a,disabled:r,emptyValueFocused:i,focusVisible:o}=e,l={root:["root",`size${(0,_.A)(n)}`,r&&"disabled",o&&"focusVisible",a&&"readOnly"],label:["label","pristine"],labelEmptyValue:[i&&"labelEmptyValueActive"],icon:["icon"],iconEmpty:["iconEmpty"],iconFilled:["iconFilled"],iconHover:["iconHover"],iconFocus:["iconFocus"],iconActive:["iconActive"],decimal:["decimal"],visuallyHidden:["visuallyHidden"]};return(0,$.A)(l,pt,t)})(ee);return(0,f.jsxs)(vt,(0,d.A)({ref:V,onMouseMove:e=>{b&&b(e);const t=q.current,{right:n,left:a,width:r}=t.getBoundingClientRect();let i;i=D?(n-e.clientX)/r:(e.clientX-a)/r;let o=ft(h*i+E/2,E);o=(0,at.A)(o,E,h),R((e=>e.hover===o&&e.focus===o?e:{hover:o,focus:o})),W(!1),A&&j!==o&&A(e,o)},onMouseLeave:e=>{y&&y(e);R({hover:-1,focus:-1}),A&&-1!==j&&A(e,-1)},className:(0,w.A)(te.root,a,k&&"MuiRating-readOnly"),ownerState:ee,role:k?"img":null,"aria-label":k?c(T):null},F,{children:[Array.from(new Array(h)).map(((e,t)=>{const n=t+1,a={classes:te,disabled:o,emptyIcon:l,focus:N,getLabelText:c,highlightSelectedOnly:m,hover:j,icon:p,IconContainerComponent:g,name:z,onBlur:Y,onChange:Q,onClick:X,onFocus:K,ratingValue:T,ratingValueRounded:H,readOnly:k,ownerState:ee},r=n===Math.ceil(T)&&(-1!==j||-1!==N);if(E<1){const e=Array.from(new Array(1/E));return(0,f.jsx)(bt,{className:(0,w.A)(te.decimal,r&&te.iconActive),ownerState:ee,iconActive:r,children:e.map(((t,r)=>{const i=ft(n-1+(r+1)*E,E);return(0,f.jsx)(wt,(0,d.A)({},a,{isActive:!1,itemValue:i,labelProps:{style:e.length-1===r?{}:{width:i===T?(r+1)*E*100+"%":"0%",overflow:"hidden",position:"absolute"}}}),i)}))},n)}return(0,f.jsx)(wt,(0,d.A)({},a,{isActive:r,itemValue:n}),n)})),!k&&!o&&(0,f.jsxs)(At,{className:(0,w.A)(te.label,te.labelEmptyValue),ownerState:ee,children:[(0,f.jsx)("input",{className:te.visuallyHidden,value:"",id:`${z}-empty`,type:"radio",name:z,checked:null==H,onFocus:()=>Z(!0),onBlur:()=>Z(!1),onChange:Q}),(0,f.jsx)("span",{className:te.visuallyHidden,children:s})]})]}))}));function St(e){var t,n;let{variant:a="secondary",body:i,rating:o,user:l}=e;return r.createElement(j.A,{minWidth:"100%",alignItems:"center"},r.createElement(j.A,{width:"80%",alignItems:"center"},"secondary"===a&&r.createElement(r.Fragment,null,r.createElement(nt,{alt:"Resmy Sharp",src:l.avatar.src,sx:{width:48,height:48,mb:3}},null===(t=l.firstName)||void 0===t||null===(n=t.at)||void 0===n?void 0:n.call(t,0)),r.createElement(Ct,{name:"comment-rating",readOnly:!0,value:o,sx:{color:"primary.main"}})),r.createElement(N.A,{color:"#232529",fontFamily:"Gotham-Book",textAlign:"center",mt:3,mb:2.5},r.createElement(c.A,{dangerouslySetInnerHTML:{__html:i}})),r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",fontWeight:500,mb:.5},l.firstName," ",l.lastName),r.createElement(N.A,{color:"primary"===a?"primary.light":"primary.main",fontFamily:"Gotham-Book",fontStyle:"primary"===a?"normal":"italic"},l.city)))}var Ft=(0,Ve.A)((0,f.jsx)("path",{d:"M15.41 7.41 14 6l-6 6 6 6 1.41-1.41L10.83 12z"}),"ChevronLeftSharp"),zt=(0,Ve.A)((0,f.jsx)("path",{d:"M10 6 8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"}),"ChevronRightSharp");const It=e=>{let{variant:t="secondary",title:n,subtitle:a,comments:i=[]}=e;const{0:o,1:l}=(0,r.useState)(0),s=(0,r.useRef)(null),m=e=>{var t,n;null==s||null===(t=s.current)||void 0===t||null===(n=t.scrollTo)||void 0===n||n.call(t,{left:e,behavior:"smooth"})},d=e=>{if(null==s||!s.current)return;const t="left"===e?s.current.scrollLeft-s.current.clientWidth:s.current.scrollLeft+s.current.clientWidth;m(t)};return r.createElement(j.A,{position:"relative",height:{xs:"fit-content",md:542},justifyContent:"center",alignItems:"center",px:3,py:5,bgcolor:"white",overflow:"hidden"},"primary"===t&&r.createElement(j.A,{textAlign:"center",mb:3},r.createElement(N.A,{color:"primary.light",fontFamily:"Gotham-Medium",fontSize:16,mb:1.5},n),r.createElement(N.A,{color:"primary",fontFamily:"Gotham-Medium",fontSize:32},a)),r.createElement(j.A,{ref:s,position:"relative",direction:"row",sx:{overflow:"auto",scrollSnapType:"x mandatory","& > *":{scrollSnapAlign:"center"},"::-webkit-scrollbar":{display:"none"}},onScroll:()=>{if(null==s||!s.current)return;const e=Math.round(s.current.scrollLeft/s.current.clientWidth);e!==o&&l(e)}},i.map((e=>r.createElement(St,Object.assign({key:e.user.firstName+e.user.lastName+e.user.city},e,{variant:t}))))),"primary"===t&&r.createElement(j.A,{direction:"row",gap:2,mt:6},i.map(((e,t)=>r.createElement(c.A,{key:e.user.firstName+e.user.lastName+e.user.city,width:"12px",height:"12px",borderRadius:"6px",bgcolor:t===o?"primary.main":"primary.light",sx:{cursor:"pointer"},onClick:()=>(e=>{null!=s&&s.current&&m(s.current.clientWidth*e)})(t)})))),"secondary"===t&&r.createElement(r.Fragment,null,r.createElement(ue.A,{sx:{position:"absolute",top:"50%",left:{xs:16,md:94},zIndex:10,transform:"translateY(-50%)",color:"primary.main",p:0},onClick:()=>d("left")},r.createElement(Ft,{sx:{width:48,height:48}})),r.createElement(ue.A,{sx:{position:"absolute",top:"50%",right:{xs:16,md:94},zIndex:10,transform:"translateY(-50%)",color:"primary.main",p:0},onClick:()=>d("right")},r.createElement(zt,{sx:{width:48,height:48}}))))};var Mt=n(54506),Ht=n(86462);const Dt=(0,r.createContext)({activeTag:null,setActiveTag:()=>{}});var jt=()=>(0,r.useContext)(Dt),Nt=n(32756),Rt=n(46266);const Tt={getDynamicContent:(e,t)=>`https://content.crossborderxpress.com/${e}?id=${t}`},Bt=Rt.A.create();let Pt=function(){function e(){this._endpoints={...Tt}}return e.prototype.getComponent=async function(e,t){return(await Bt.get(this._endpoints.getDynamicContent(e,t))).data[0]},e}();var Lt=n(20162);const Ot={reverseGeocode:"https://d21re3101rblr4.cloudfront.net/prod/get-geo-location"};let Gt=function(){function e(){this._endpoints={...Ot}}return e.prototype.reverseGeocode=async function(e){const t=await Lt.o.get(this._endpoints.reverseGeocode,{params:{latitude:e.latitude,longitude:e.longitude}});return{country:t.data.Country,region:t.data.Region,subRegion:t.data.SubRegion,zipCode:t.data.ZipCode||null}},e}();const Wt=new Pt;function Ut(e){var t,n;let{contentCardId:i,imageMaxWidth:o}=e;const{language:l}=(0,a.useI18next)(),{activeTag:s}=jt(),{currentPosition:c}=(0,Nt.u9)(),{pathname:m}=(0,Ht.useLocation)(),{0:d,1:u}=(0,r.useState)(null),p=m.includes("/philanthropy")?600:null!=o?o:420;if((0,r.useEffect)((()=>{(async()=>{try{const e=await Wt.getComponent("contentcards",i);if(!e)return;if(Array.isArray(e.geo_restrictions)&&null!=c&&c.coords){const t=await(new Gt).reverseGeocode(c.coords);if(e.geo_restrictions.length&&!e.geo_restrictions.some((e=>e.country===t.country&&e.region===t.region&&e.subRegion===t.subRegion&&(!e.zipCode||e.zipCode===t.zipCode))))return u(null)}u(e)}catch{return}})()}),[l,null==c?void 0:c.coords]),!d)return null;const g=d[`title_${l}`],h=d[`htmlContent_${l}`],x=d.detailsLink,f=d[`detailsText_${l}`],v=d[`callToAction_${l}`],A=d[`video_url_${l}`],y="es"===l&&null!==(t=d.mainImage_es)&&void 0!==t&&t.url?d.mainImage_es:d.mainImage,b=(0,Mt.A)(null!==(n=null==h?void 0:h.matchAll(/<span[^>]*>\s*([^<]+?)\s*<\/span>/g))&&void 0!==n?n:[]).map((e=>e[1].trim()));return null===s||b.includes(s)?r.createElement(j.A,{width:"100%",bgcolor:d.primaryColor||"#FFFFFF"},r.createElement(j.A,{flexDirection:{xs:"column-reverse",md:"row"},alignItems:"center",gap:{xs:4,md:10},className:"container",borderRadius:2,padding:"2em",py:6},A?r.createElement(j.A,{width:"100%",maxWidth:p,height:430,borderRadius:"12px",overflow:"hidden"},r.createElement(he,{url:A})):r.createElement("img",{src:y.url,alt:d.alt,style:{width:"100%",maxWidth:p,height:430,borderRadius:"12px",alignSelf:"center",display:"flex",objectFit:"cover"}}),r.createElement(j.A,{width:"100%",px:{xs:2,md:0}},r.createElement(j.A,{flexDirection:"row",justifyContent:"space-between",alignItems:"center",gap:2,mb:2.5},r.createElement(N.A,{color:"primary.main",fontSize:32,fontWeight:700},g),x&&f?r.createElement(_e.Link,{to:x},r.createElement(N.A,{color:"primary.light",fontWeight:700,noWrap:!0},f)):null),r.createElement(te.A,{content:h}),d.link&&v?r.createElement(_e.Link,{to:d.link},r.createElement(de.A,{id:d.label,variant:"contained",size:"large",sx:{width:200,mt:2.5}},v)):null))):null}function qt(e){let{features:t,headers:n}=e;return r.createElement(c.A,{width:"100%",mb:4,p:5,borderColor:"secondary.light",border:"1px solid",borderRadius:3,bgcolor:"white",overflow:"auto"},r.createElement(c.A,{component:"table",width:"100%",sx:{borderCollapse:"collapse",overflow:"hidden"},bgcolor:"white"},r.createElement(c.A,{component:"thead",bgcolor:"transparent"},r.createElement("tr",null,n.map(((e,t)=>{var n,a;return r.createElement(c.A,{key:e.label,component:"th",p:"12px 16px",textAlign:null!==(n=e.textAlign)&&void 0!==n?n:"left"},t>0?r.createElement(N.A,{color:"#FF3094",fontFamily:e.bold?"Gotham-Medium":"Gotham-Book",fontSize:20,textAlign:null!==(a=e.textAlign)&&void 0!==a?a:"left"},e.label):null)})))),r.createElement("tbody",null,t.map(((e,n)=>r.createElement(c.A,{key:e[0].id,component:"tr",borderBottom:n===t.length-1?void 0:"1px solid #FF3094"},e.map(((e,t)=>{var n;return r.createElement(c.A,{key:e.id,component:"td",p:"16px",bgcolor:"transparent",width:0===t?"30%":void 0},r.createElement(N.A,{color:"primary.main",fontFamily:0===t?"Gotham-Bold":"Gotham-Book",fontSize:20,textAlign:null!==(n=e.textAlign)&&void 0!==n?n:"left"},e.label))}))))))))}function Vt(e){let{features:t,headers:n}=e;return r.createElement(c.A,{component:"table",width:"100%",sx:{borderCollapse:"collapse",borderRadius:"8px",overflow:"hidden"}},r.createElement(c.A,{component:"thead",bgcolor:"warning.main"},r.createElement("tr",null,n.map(((e,t)=>{var a,i;return r.createElement(c.A,{key:e.label,component:"th",p:2,borderRight:t===n.length-1?void 0:"4px solid white",textAlign:null!==(a=e.textAlign)&&void 0!==a?a:"left"},r.createElement(N.A,{color:"primary.main",fontFamily:e.bold?"Gotham-Medium":"Gotham-Book",fontSize:16,textAlign:null!==(i=e.textAlign)&&void 0!==i?i:"center"},e.label))})))),r.createElement("tbody",null,t.map(((e,n)=>r.createElement(c.A,{key:e[0].id,component:"tr",borderBottom:n===t.length-1?void 0:"4px solid white"},e.map(((t,n)=>{var a;return r.createElement(c.A,{key:t.id,component:"td",p:2,bgcolor:"#FBFBFB",borderRight:n===e.length-1?void 0:"4px solid white"},r.createElement(N.A,{color:"primary.main",fontFamily:t.bold?"Gotham-Medium":"Gotham-Book",textAlign:null!==(a=t.textAlign)&&void 0!==a?a:"left"},t.label))})))))))}const Qt={flat:"secondary.main",primary:"primary.light"};function Xt(e){let{variant:t="primary",title:n,subtitle:a,children:i,headers:o,features:l,disclaimer:s,backgroundColor:c}=e;const m="flat"===t;return r.createElement(j.A,{component:"section",bgcolor:c,py:{xs:5,md:12.5}},r.createElement(j.A,{className:"container",px:{xs:3,md:1}},r.createElement(j.A,{textAlign:"center",mb:6},r.createElement(N.A,{component:"h2",color:Qt[t],fontFamily:"Gotham-Medium",fontSize:m?{xs:24,md:36}:16,mb:m?0:1.5},n),!!a&&r.createElement(N.A,{component:"h3",color:"primary",fontFamily:"Gotham-Medium",fontSize:32},a)),r.createElement(j.A,{direction:{xs:"column",md:"row"},width:"100%",gap:5},!!i&&r.createElement(re,{flex:1,sx:{"& p":{mb:0}},innerHtml:i}),r.createElement(j.A,{flex:1,overflow:"auto"},m?r.createElement(qt,{headers:o,features:l}):r.createElement(Vt,{headers:o,features:l}),s?r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",fontSize:12,fontStyle:"italic",textAlign:"left",mt:2},r.createElement(re,{component:"span",innerHtml:s})):null))))}var Kt=n(19062),Yt=n(67316),Jt=n(74353),Zt=n.n(Jt),en=n(16382);const tn={[en.Gu.High]:"#EF60A3",[en.Gu.Regular]:"#3F2B56"},nn={[en.Gu.High]:"#FFFFFF",[en.Gu.Regular]:"#FFFFFF"};function an(e){let{year:t,month:n,monthSeasonsMap:a}=e;const{i18n:i}=(0,B.useTranslation)(),o=(0,en.vn)(i.language),l=(0,en.Ri)(t,n);return r.createElement(c.A,{bgcolor:"#FFFFFF",pt:1,pb:2,px:1.5,borderRadius:8},r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",fontSize:32,fontWeight:500,textAlign:"center",mb:3},(0,en.S2)(i.language)[n]),r.createElement(c.A,{display:"grid",gridTemplateColumns:"repeat(7, 1fr)",gap:.25,borderRadius:4,overflow:"hidden"},o.map((e=>r.createElement(c.A,{key:e,width:"100%",height:46,display:"flex",justifyContent:"center",alignItems:"center",bgcolor:"#F4F5F8"},r.createElement(N.A,{fontSize:24},e)))),l.map(((e,t)=>{let{day:n}=e;if(!n)return r.createElement(c.A,{key:100*t,bgcolor:"#F4F5F8"});let i=null;if(a[en.Gu.High])for(const r of a[en.Gu.High])if(n>=r.from&&(!r.to||r.to&&n<=r.to)){i=en.Gu.High;break}if(!i&&a[en.Gu.Regular])for(const r of a[en.Gu.Regular])if(n>=r.from&&(!r.to||r.to&&n<=r.to)){i=en.Gu.Regular;break}return r.createElement(c.A,{key:n,width:"100%",height:32,display:"flex",justifyContent:"center",alignItems:"center",bgcolor:i?tn[i]:"#F4F5F8"},r.createElement(N.A,{color:i?nn[i]:"#000000"},n))}))))}const rn=Zt()(),on=rn.year(),ln=rn.month()+1,sn=e=>Zt()(`${on}-${e}-01`,"YYYY-MM-DD"),cn=[sn("01"),sn("02"),sn("03"),sn("04"),sn("05"),sn("06"),sn("07"),sn("08"),sn("09"),sn("10"),sn("11"),sn("12")],mn=e=>e?ln:Math.ceil(ln/2);function dn(e){let{title:t,subtitle:n,children:a,seasons:i,calendarHeader:o}=e;const{t:l}=(0,B.useTranslation)(),s=(0,Nt.al)(),{0:m,1:d}=(0,r.useState)((()=>mn(s)));(0,r.useEffect)((()=>{d(mn(s))}),[s]);const u=e=>{!s&&(e<1||e>6)||s&&(e<1||e>12)||d(e)};return r.createElement(j.A,{component:"section",py:{xs:5,md:12.5},bgcolor:"white"},r.createElement(c.A,{className:"container",px:{xs:3,md:1}},r.createElement(j.A,{textAlign:"center",mb:6},r.createElement(N.A,{color:"primary.light",fontFamily:"Gotham-Medium",fontSize:16,mb:1.5},t),r.createElement(N.A,{color:"primary",fontFamily:"Gotham-Medium",fontSize:32},n)),r.createElement(j.A,{direction:{xs:"column",lg:"row"},width:"100%",gap:5},r.createElement(j.A,{flex:1,sx:{"& p":{mb:0}},dangerouslySetInnerHTML:{__html:a}}),r.createElement(j.A,{flex:1,bgcolor:"#F3F2F5",borderRadius:"8px",p:4},r.createElement(j.A,{flexDirection:{xs:"column",md:"row"},justifyContent:"space-between",alignItems:"center",gap:3,mb:3.5},r.createElement(N.A,{variant:"h2",color:"primary.main",fontFamily:"Gotham-Medium",fontSize:24,fontWeight:500},o.replace("{{year}}",on.toString())),r.createElement(j.A,{flexDirection:"row",gap:3.5},r.createElement(ue.A,{sx:{display:"flex",justifyContent:"center",alignItems:"center",width:48,height:48,borderRadius:24,borderStyle:"solid",borderWidth:1,borderColor:"primary.main",color:"primary.main"},onClick:()=>u(m-1)},r.createElement(Kt.A,null)),r.createElement(ue.A,{sx:{display:"flex",justifyContent:"center",alignItems:"center",width:48,height:48,borderRadius:24,borderStyle:"solid",borderWidth:1,borderColor:"primary.main",color:"primary.main"},onClick:()=>u(m+1)},r.createElement(Yt.A,null)))),r.createElement(c.A,{display:"grid",gridTemplateColumns:{xs:"repeat(1, 1fr)",md:"repeat(2, 1fr)"},gap:3,justifyContent:"center"},s?r.createElement(an,{year:cn[m-1].year(),month:cn[m-1].month(),monthSeasonsMap:i[cn[m-1].month()]}):cn.filter(((e,t)=>t+1>=2*m-1&&t+1<=2*m)).map((e=>r.createElement(an,{key:`${e.year()}-${e.month()}`,year:e.year(),month:e.month(),monthSeasonsMap:i[e.month()]})))),r.createElement(j.A,{flexDirection:"row",justifyContent:{xs:"center",md:"flex-start"},gap:4,mt:3},r.createElement(j.A,{width:"fit-content"},r.createElement(c.A,{width:"100%",height:32,bgcolor:"primary.main",borderRadius:.5}),r.createElement(N.A,{textAlign:"center"},l("tickets_service.seasons.regular"))),r.createElement(j.A,{width:"fit-content"},r.createElement(c.A,{width:"100%",height:32,bgcolor:"primary.light",borderRadius:.5}),r.createElement(N.A,{textAlign:"center"},l("tickets_service.seasons.high"))))))))}var un=n(43042),pn=n(59775),gn=n(35359),hn=n(42032),xn=n(55844),fn=n(43731),vn=n(82022),An=n(71543),yn=n(57050),bn=n(43354);var En=(0,n(67163).A)();const wn="/images/parking/lots-map-highlighted",$n={[bn.XD.Valet]:{en:`${wn}/cbx_parking_lots_map_valet_en.png`,es:`${wn}/cbx_parking_lots_map_valet_es.png`},[bn.XD.VIP]:{en:`${wn}/cbx_parking_lots_map_vip_en.png`,es:`${wn}/cbx_parking_lots_map_vip_es.png`},[bn.XD.Premium]:{en:`${wn}/cbx_parking_lots_map_premium_en.png`,es:`${wn}/cbx_parking_lots_map_premium_es.png`},[bn.XD.Standard]:{en:`${wn}/cbx_parking_lots_map_standar_en.png`,es:`${wn}/cbx_parking_lots_map_standar_es.png`},[bn.XD.Economy]:{en:`${wn}/cbx_parking_lots_map_economy_en.png`,es:`${wn}/cbx_parking_lots_map_economy_es.png`},[bn.XD.LongStay]:{en:`${wn}/cbx_parking_lots_map_long_term_en.png`,es:`${wn}/cbx_parking_lots_map_long_term_es.png`},[bn.kx.Valet]:{en:`${wn}/cbx_parking_lots_map_valet_en.png`,es:`${wn}/cbx_parking_lots_map_valet_es.png`},[bn.kx.VIP]:{en:`${wn}/cbx_parking_lots_map_vip_en.png`,es:`${wn}/cbx_parking_lots_map_vip_es.png`},[bn.kx.Premium]:{en:`${wn}/cbx_parking_lots_map_premium_en.png`,es:`${wn}/cbx_parking_lots_map_premium_es.png`},[bn.kx.Standard]:{en:`${wn}/cbx_parking_lots_map_standar_en.png`,es:`${wn}/cbx_parking_lots_map_standar_es.png`},[bn.kx.Economy]:{en:`${wn}/cbx_parking_lots_map_economy_en.png`,es:`${wn}/cbx_parking_lots_map_economy_es.png`},[bn.kx.Street]:{en:`${wn}/cbx_parking_lots_map_street_en.png`,es:`${wn}/cbx_parking_lots_map_street_es.png`}};function _n(e){var t;let{open:n,onClose:a,parkingLotSection:i}=e;const{i18n:o}=(0,B.useTranslation)(),l=null===(t=$n[i])||void 0===t?void 0:t[o.language];return r.createElement(pe.A,{open:n,onClose:a},r.createElement(En,{p:4},r.createElement(N.A,{color:"primary.main",fontSize:18,sx:{textDecoration:"underline",cursor:"pointer"},onClick:a},"Close X"),r.createElement("img",{src:l,alt:"Parking Lots highlighted",style:{width:"100%",maxWidth:400}})))}function kn(e){let{id:t,color:n,title:a,title_color:i,lots_description:o,time_to_terminal:l,tag:s,pricing:m,onSubmit:d}=e;const{t:u}=(0,B.useTranslation)(),{0:p,1:g}=(0,r.useState)(!1),h=(0,bn.tY)(t),x=t===bn.XD.LongStay?u("parking_service.details.for_6_days"):"";return r.createElement(q.A,{sx:{width:348,borderRadius:1.5,p:0,bgcolor:"#F0F0F4",border:"none",overflow:"hidden"}},r.createElement(_n,{open:p,parkingLotSection:t,onClose:()=>{g(!1)}}),r.createElement(c.A,{bgcolor:n,py:.5,textAlign:"center"},r.createElement(N.A,{color:i,fontFamily:"Gotham-Medium",fontSize:18},a)),r.createElement(j.A,{spacing:2.5,p:3},r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",fontSize:16,textAlign:"center"},o),r.createElement(j.A,{direction:"row",justifyContent:"center",alignItems:"center",spacing:1},r.createElement(yn.A,{sx:{color:"primary.main",fontSize:28}}),r.createElement(N.A,{color:"primary.main",fontSize:16},l)),r.createElement(j.A,{direction:"row",alignItems:"center",spacing:2},r.createElement(vn.A,{label:s,sx:{bgcolor:"warning.main",color:"primary.main",fontWeight:600,fontSize:13,borderRadius:"6px",height:32}}),r.createElement(N.A,{color:"primary.main",fontSize:15,noWrap:!0,sx:{textDecoration:"underline",cursor:"pointer","&:hover":{textDecoration:"none"}},onClick:()=>{g(!0)}},u("parking_service.view_map"))),r.createElement(j.A,{spacing:.5},r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",fontSize:26,textAlign:"center"},u("parking_service.parking_lots_seasons.low")),r.createElement(N.A,{color:"primary",fontSize:15},u(h?"parking_service.reservation":"parking_service.drive_up"),":"),r.createElement(j.A,{direction:"row",alignItems:"baseline",spacing:.5},r.createElement(N.A,{color:"primary",fontFamily:"Gotham-Medium",fontSize:40},"$",m.low[h?"reservation":"drive_in"]),r.createElement(N.A,{color:"primary",fontSize:15},u("usd_per_day")," ",x)),h?r.createElement(N.A,{color:"primary",fontSize:15},m.low.drive_in>-1?`${u("parking_service.drive_up")}: $${m.low.drive_in} ${u("usd_per_day")}`:u("parking_service.drive_up_not_available")):null,h?null:r.createElement(N.A,{color:"primary",fontSize:15},m.low.reservation>-1?`${u("parking_service.reservation")}: $${m.low.reservation} ${u("usd_per_day")}`:u("parking_service.reservations_not_available"))),r.createElement(An.A,{sx:{borderColor:"primary.main",borderBottomWidth:2}}),r.createElement(j.A,{spacing:.5},r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",fontSize:26,textAlign:"center"},u("parking_service.parking_lots_seasons.high")),r.createElement(N.A,{color:"primary",fontSize:15},u(h?"parking_service.reservation":"parking_service.drive_up"),":"),r.createElement(j.A,{direction:"row",alignItems:"baseline",spacing:.5},r.createElement(N.A,{color:"primary",fontFamily:"Gotham-Medium",fontSize:40},"$",m.high[h?"reservation":"drive_in"]),r.createElement(N.A,{color:"primary",fontSize:15},u("usd_per_day")," ",x)),h?r.createElement(N.A,{color:"primary",fontSize:15},m.high.drive_in>-1?`${u("parking_service.drive_up")}: $${m.high.drive_in} ${u("usd_per_day")}`:u("parking_service.drive_up_not_available")):null,h?null:r.createElement(N.A,{color:"primary",fontSize:15},m.high.reservation>-1?`${u("parking_service.reservation")}: $${m.high.reservation} ${u("usd_per_day")}`:u("parking_service.reservations_not_available"))),h&&r.createElement(de.A,{variant:"contained",size:"large",fullWidth:!0,sx:{mt:1,fontSize:16,py:1.5},onClick:d},u("parking_service.reserve_now"))))}var Cn=function(e){return e[e.Reservation=0]="Reservation",e[e.DriveIn=1]="DriveIn",e}(Cn||{});const Sn={[en.Gu.Regular]:"parking_service.current_season.regular",[en.Gu.High]:"parking_service.current_season.high"};function Fn(e){var t,n;let{title:a,subtitle:i,season:o,config:l,containerId:s}=e;const{t:d}=(0,B.useTranslation)(),{cart:u}=(0,hn.A)(),{0:p,1:g}=(0,r.useState)(Cn.Reservation),h=()=>{var e,t,n;const a=null===(e=u.items.find((e=>e.item.type===en.C0.Ticket)))||void 0===e?void 0:e.item;if(!a)return void(0,_e.navigate)("/#parking");const[r]=a.departureDate.split("T"),[i]=(null!==(t=a.returnDate)&&void 0!==t?t:"T").split("T"),o={entryDate:r,entryTime:a.departureDate,exitDate:i,exitTime:null!==(n=a.returnDate)&&void 0!==n?n:"",numberOfVehicles:1};xn.D.setItem(fn.jP,o),(0,_e.navigate)("/checkout/parking")};return r.createElement(c.A,{id:s,bgcolor:"white",py:6},r.createElement(m.A,{maxWidth:"lg"},r.createElement(j.A,{spacing:5},r.createElement(j.A,{textAlign:"center",mb:6},r.createElement(N.A,{color:"primary.light",fontFamily:"Gotham-Medium",fontSize:16,mb:1.5},a),r.createElement(N.A,{color:"primary",fontFamily:"Gotham-Medium",fontSize:32},i)),r.createElement(j.A,{direction:{xs:"column",md:"row"},justifyContent:"space-between",gap:4},r.createElement(un.t,{value:p,"aria-label":"lots-tabs",variant:"scrollable",scrollButtons:"auto",onChange:(e,t)=>{g(t)}},r.createElement(pn.o,{label:d("parking_service.reservation_required")}),r.createElement(pn.o,{label:d("parking_service.no_reservation_required")})),r.createElement(j.A,{width:"fit-content",justifyContent:"center",height:48,px:2,border:"3px solid",borderColor:"primary.light",borderRadius:"8px"},r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",noWrap:!0},d(Sn[o])))),r.createElement(gn.A,{value:p,index:Cn.Reservation},r.createElement(j.A,{direction:"row",flexWrap:"wrap",justifyContent:"center",gap:6},null==l||null===(t=l.reservation)||void 0===t?void 0:t.map((e=>r.createElement(kn,Object.assign({},e,{key:e.id,onSubmit:h})))))),r.createElement(gn.A,{value:p,index:Cn.DriveIn},r.createElement(j.A,{direction:"row",flexWrap:"wrap",justifyContent:"center",gap:6},null==l||null===(n=l.drive_in)||void 0===n?void 0:n.map((e=>r.createElement(kn,Object.assign({},e,{key:e.id,onSubmit:h})))))))))}var zn=n(31968),In=n(64101),Mn=n(771);function Hn(e){return(0,S.Ay)("MuiAlert",e)}var Dn=(0,C.A)("MuiAlert",["root","action","icon","message","filled","colorSuccess","colorInfo","colorWarning","colorError","filledSuccess","filledInfo","filledWarning","filledError","outlined","outlinedSuccess","outlinedInfo","outlinedWarning","outlinedError","standard","standardSuccess","standardInfo","standardWarning","standardError"]),jn=(0,Ve.A)((0,f.jsx)("path",{d:"M20,12A8,8 0 0,1 12,20A8,8 0 0,1 4,12A8,8 0 0,1 12,4C12.76,4 13.5,4.11 14.2, 4.31L15.77,2.74C14.61,2.26 13.34,2 12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0, 0 22,12M7.91,10.08L6.5,11.5L11,16L21,6L19.59,4.58L11,13.17L7.91,10.08Z"}),"SuccessOutlined"),Nn=(0,Ve.A)((0,f.jsx)("path",{d:"M12 5.99L19.53 19H4.47L12 5.99M12 2L1 21h22L12 2zm1 14h-2v2h2v-2zm0-6h-2v4h2v-4z"}),"ReportProblemOutlined"),Rn=(0,Ve.A)((0,f.jsx)("path",{d:"M11 15h2v2h-2zm0-8h2v6h-2zm.99-5C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8z"}),"ErrorOutline"),Tn=(0,Ve.A)((0,f.jsx)("path",{d:"M11,9H13V7H11M12,20C7.59,20 4,16.41 4,12C4,7.59 7.59,4 12,4C16.41,4 20,7.59 20, 12C20,16.41 16.41,20 12,20M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10, 10 0 0,0 12,2M11,17H13V11H11V17Z"}),"InfoOutlined"),Bn=n(49350);const Pn=["action","children","className","closeText","color","components","componentsProps","icon","iconMapping","onClose","role","severity","slotProps","slots","variant"],Ln=(0,qe.h)("MuiAlert"),On=(0,k.Ay)(q.A,{name:"MuiAlert",slot:"Root",overridesResolver:(e,t)=>{const{ownerState:n}=e;return[t.root,t[n.variant],t[`${n.variant}${(0,_.A)(n.color||n.severity)}`]]}})((({theme:e})=>{const t="light"===e.palette.mode?Mn.e$:Mn.a,n="light"===e.palette.mode?Mn.a:Mn.e$;return(0,d.A)({},e.typography.body2,{backgroundColor:"transparent",display:"flex",padding:"6px 16px",variants:[...Object.entries(e.palette).filter((([,e])=>e.main&&e.light)).map((([a])=>({props:{colorSeverity:a,variant:"standard"},style:{color:e.vars?e.vars.palette.Alert[`${a}Color`]:t(e.palette[a].light,.6),backgroundColor:e.vars?e.vars.palette.Alert[`${a}StandardBg`]:n(e.palette[a].light,.9),[`& .${Dn.icon}`]:e.vars?{color:e.vars.palette.Alert[`${a}IconColor`]}:{color:e.palette[a].main}}}))),...Object.entries(e.palette).filter((([,e])=>e.main&&e.light)).map((([n])=>({props:{colorSeverity:n,variant:"outlined"},style:{color:e.vars?e.vars.palette.Alert[`${n}Color`]:t(e.palette[n].light,.6),border:`1px solid ${(e.vars||e).palette[n].light}`,[`& .${Dn.icon}`]:e.vars?{color:e.vars.palette.Alert[`${n}IconColor`]}:{color:e.palette[n].main}}}))),...Object.entries(e.palette).filter((([,e])=>e.main&&e.dark)).map((([t])=>({props:{colorSeverity:t,variant:"filled"},style:(0,d.A)({fontWeight:e.typography.fontWeightMedium},e.vars?{color:e.vars.palette.Alert[`${t}FilledColor`],backgroundColor:e.vars.palette.Alert[`${t}FilledBg`]}:{backgroundColor:"dark"===e.palette.mode?e.palette[t].dark:e.palette[t].main,color:e.palette.getContrastText(e.palette[t].main)})})))]})})),Gn=(0,k.Ay)("div",{name:"MuiAlert",slot:"Icon",overridesResolver:(e,t)=>t.icon})({marginRight:12,padding:"7px 0",display:"flex",fontSize:22,opacity:.9}),Wn=(0,k.Ay)("div",{name:"MuiAlert",slot:"Message",overridesResolver:(e,t)=>t.message})({padding:"8px 0",minWidth:0,overflow:"auto"}),Un=(0,k.Ay)("div",{name:"MuiAlert",slot:"Action",overridesResolver:(e,t)=>t.action})({display:"flex",alignItems:"flex-start",padding:"4px 0 0 16px",marginLeft:"auto",marginRight:-8}),qn={success:(0,f.jsx)(jn,{fontSize:"inherit"}),warning:(0,f.jsx)(Nn,{fontSize:"inherit"}),error:(0,f.jsx)(Rn,{fontSize:"inherit"}),info:(0,f.jsx)(Tn,{fontSize:"inherit"})},Vn=r.forwardRef((function(e,t){const n=Ln({props:e,name:"MuiAlert"}),{action:a,children:r,className:i,closeText:o="Close",color:l,components:s={},componentsProps:c={},icon:m,iconMapping:p=qn,onClose:g,role:h="alert",severity:x="success",slotProps:v={},slots:A={},variant:y="standard"}=n,b=(0,u.A)(n,Pn),E=(0,d.A)({},n,{color:l,severity:x,variant:y,colorSeverity:l||x}),k=(e=>{const{variant:t,color:n,severity:a,classes:r}=e,i={root:["root",`color${(0,_.A)(n||a)}`,`${t}${(0,_.A)(n||a)}`,`${t}`],icon:["icon"],message:["message"],action:["action"]};return(0,$.A)(i,Hn,r)})(E),C={slots:(0,d.A)({closeButton:s.CloseButton,closeIcon:s.CloseIcon},A),slotProps:(0,d.A)({},c,v)},[S,F]=(0,Ke.A)("closeButton",{elementType:ue.A,externalForwardedProps:C,ownerState:E}),[z,I]=(0,Ke.A)("closeIcon",{elementType:Bn.A,externalForwardedProps:C,ownerState:E});return(0,f.jsxs)(On,(0,d.A)({role:h,elevation:0,ownerState:E,className:(0,w.A)(k.root,i),ref:t},b,{children:[!1!==m?(0,f.jsx)(Gn,{ownerState:E,className:k.icon,children:m||p[x]||qn[x]}):null,(0,f.jsx)(Wn,{ownerState:E,className:k.message,children:r}),null!=a?(0,f.jsx)(Un,{ownerState:E,className:k.action,children:a}):null,null==a&&g?(0,f.jsx)(Un,{ownerState:E,className:k.action,children:(0,f.jsx)(S,(0,d.A)({size:"small","aria-label":o,title:o,color:"inherit",onClick:g},F,{children:(0,f.jsx)(z,(0,d.A)({fontSize:"small"},I))}))}):null]}))}));var Qn=Vn,Xn=n(49785),Kn=n(52083),Yn=n(37901);const Jn=e=>{let{name:t,label:n,placeholder:a,maxDate:i,minDate:o,onChange:l,...s}=e;const{t:c}=(0,B.useTranslation)(),{control:m,formState:d}=(0,Xn.xW)(),u=(0,Kn.h)(d,t),p=e=>t=>{t&&t.isValid()&&e(t.format("YYYY-MM-DD"))};return r.createElement(Xn.xI,{control:m,name:t,render:e=>{var t;let{field:l}=e;return r.createElement(j.A,{direction:"column",gap:"8px"},r.createElement(N.A,{variant:"body2",color:"secondary",fontWeight:700},n),r.createElement(Yn.l,Object.assign({value:l.value?Zt()(l.value):null,label:a,maxDate:i,minDate:o,sx:{width:"100%"},onChange:p(l.onChange),slotProps:{...s.slotProps,textField:{...null===(t=s.slotProps)||void 0===t?void 0:t.textField,fullWidth:!0,variant:"outlined",error:!!u,onBlur:l.onBlur,helperText:u?c(`${u.message}`):""}}},s)))}})};var Zn=n(9019),ea=n(97217),ta=n(58848),na=n(98863),aa=n(26798);let ra=function(e){return e.chat="chat",e.contactForm="contactForm",e}({});const ia={orgId:"00DKj00000EAUqM",features:{[ra.chat]:{enabled:Boolean("1"),channelName:"CBX",connectionUrl:"https://crossborderxpressmx.my.site.com/ESWCBX1762120341728",scrt2Url:"https://crossborderxpressmx.my.salesforce-scrt.com"},[ra.contactForm]:{enabled:Boolean("1"),prodValues:Boolean("1"),submitUrl:"https://webto.salesforce.com/servlet/servlet.WebToCase?encoding=UTF8&orgId=00DKj00000EAUqM",faqUrl:"https://crossborderxpressmx.my.site.com/apipublica/services/apexrest/PreguntasFAQ",recaptchaEnabled:Boolean("1")}}},oa={en:[],es:[]},la=ia.features[ra.contactForm].prodValues,sa={ORG_ID:"orgid",RET_URL:"retURL",NAME:"name",EMAIL:"email",PHONE:"phone",SUBJECT:"subject",DESCRIPTION:"description",CATEGORY:la?"00NKj00001MkenT":"00NKU000005nCbF",QUESTION:la?"00NKj00001MkenU":"00NKU000005nCbK",LAST_FOUR_DIGITS:la?"00NKj00001MkenJ":"00NKU000005nBRL",PURCHASE_DATE:la?"00NKj00001Ogix1":"00NKU000005nBRQ",POSTAL_CODE:la?"00NKj00001MkenE":"00NKU000005nBRu",TICKET_NUMBER:la?"00NKj00001MkenM":"00NKU000005nCbZ",RESERVATION_NUMBER:la?"00NKj00001MkenN":"00NKU000005nCbe",TRAVEL_DATE:la?"00NKj00001Ogix6":"00NKU000005nCbf",RFC:la?"00NKj00001MkenP":"00NKU000005nCbj",COMPANY_NAME:la?"00NKj00001MkenK":"00NKU000005nCbo"},ca={[sa.NAME]:"",[sa.EMAIL]:"",[sa.PHONE]:"",[sa.CATEGORY]:"",[sa.QUESTION]:"",[sa.SUBJECT]:"",[sa.DESCRIPTION]:"",[sa.LAST_FOUR_DIGITS]:"",[sa.PURCHASE_DATE]:"",[sa.POSTAL_CODE]:"",[sa.TICKET_NUMBER]:"",[sa.RESERVATION_NUMBER]:"",[sa.TRAVEL_DATE]:"",[sa.RFC]:"",[sa.COMPANY_NAME]:""};let ma=function(){function e(){var e;this._backendSubmitUrl=`https://d21re3101rblr4.cloudfront.net/prod${null!==(e="/salesforce/contact")?e:"/salesforce/contact"}`}return e.prototype.submitContactForm=async function(e,t){await Rt.A.post(this._backendSubmitUrl,e,{headers:{"Content-Type":"application/json",...t?{"Recaptcha-Token":t}:{}}})},e}();var da=n(52848),ua=n(39781);const pa=e=>{let{children:t}=e;const n=(0,Ht.useLocation)(),{0:a,1:i}=(0,r.useState)(!1);return r.useEffect((()=>{if("true"===new URLSearchParams(n.search).get("submitted")){i(!0);const e=setTimeout((()=>{i(!1),window.history.replaceState({},"",n.pathname)}),4e3);return()=>clearTimeout(e)}}),[n]),r.createElement(c.A,{sx:{position:"fixed",bottom:16,right:16,zIndex:1300}},r.createElement(da.A,{in:a},r.createElement(Qn,{severity:"success",variant:"filled",action:r.createElement(ue.A,{color:"inherit",size:"small",onClick:()=>i(!1)},r.createElement(ua.A,{fontSize:"inherit"}))},t)))},ga="undefined"!=typeof window,ha=()=>{const{t:e}=(0,B.useTranslation)(),{categories:t}=(()=>{const{language:e}=(0,a.useI18next)(),{0:t,1:n}=(0,r.useState)(oa);return(0,r.useEffect)((()=>{(async()=>{try{const e=await Rt.A.get(ia.features[ra.contactForm].faqUrl),{data:t}=e;n(t)}catch(e){console.error("Error getting salesforce faq:",e)}})()}),[]),{categories:(null==t?void 0:t[e])||[]}})(),{ticketsConfig:n}=(0,Ie.dT)(),o=(0,Xn.mN)({defaultValues:ca}),l=(0,Xn.FH)({control:o.control,name:sa.CATEGORY}),s=(0,Xn.FH)({control:o.control,name:sa.PURCHASE_DATE}),d=(0,Xn.FH)({control:o.control,name:sa.TRAVEL_DATE}),{executeRecaptcha:u,isRecaptchaReady:p}=(0,aa.V)(),g=(0,r.useRef)(""),h=ia.features[ra.contactForm].recaptchaEnabled,x=n.features[na.Hb.SalesforceContactFormEnabled],f=(0,r.useMemo)((()=>t.map((e=>({label:e.categoryName,value:e.categoryName})))),[t]),{0:v,1:A}=(0,r.useState)([]),{0:y,1:b}=(0,r.useState)(""),{0:E,1:w}=(0,r.useState)(!1),{0:$,1:_}=(0,r.useState)(!1);(0,r.useEffect)((()=>{const e=t.find((e=>e.categoryName===l));e&&(b(e.recommendation),A(e.questions.map((e=>({label:e.question,value:e.question})))))}),[l,t]);return r.createElement(m.A,{maxWidth:"lg",sx:{padding:"2em"}},r.createElement(i.m,null,r.createElement("meta",{httpEquiv:"Content-type",content:"text/html; charset=UTF-8"}),r.createElement("title",null,e("contact_form.title"))),r.createElement(pa,null,e("contact_form.thank-you")),E&&r.createElement(Qn,{severity:"success",onClose:()=>w(!1),sx:{mb:2}},e("contact_form.thank-you")),$&&r.createElement(Qn,{severity:"error",onClose:()=>_(!1),sx:{mb:2}},e("contact_form.submit_error")),r.createElement(N.A,{color:"primary.main",fontFamily:"Gotham-Medium",fontSize:32,fontWeight:500,textAlign:"center",mb:3,variant:"h1"},e("contact_form.title")),r.createElement(Xn.Op,o,r.createElement("form",{id:"salesforce-form",action:x?void 0:ia.features[ra.contactForm].submitUrl,method:"POST",onSubmit:o.handleSubmit((async(e,t)=>{null==t||t.preventDefault();let n="";if(h&&p){const e=await u(ta.yS.contactForm);if(!e)return;n=e,g.current=e}if(x){try{const t=new ma;await t.submitContactForm({name:e[sa.NAME],email:e[sa.EMAIL],phone:e[sa.PHONE],subject:e[sa.SUBJECT],description:e[sa.DESCRIPTION],category:e[sa.CATEGORY],question:e[sa.QUESTION],lastFourDigits:e[sa.LAST_FOUR_DIGITS],purchaseDate:s||void 0,postalCode:e[sa.POSTAL_CODE],ticketNumber:e[sa.TICKET_NUMBER],reservationNumber:e[sa.RESERVATION_NUMBER],travelDate:d||void 0,rfc:e[sa.RFC],companyName:e[sa.COMPANY_NAME]},n||void 0),w(!0),o.reset()}catch{_(!0)}return}const a=document.querySelector('input[name="recaptcha_token"]');a&&(a.value=g.current);document.getElementById("salesforce-form").submit()}))},r.createElement("input",{type:"hidden",name:sa.ORG_ID,value:ia.orgId}),r.createElement("input",{type:"hidden",name:sa.RET_URL,value:ga?`${window.location.origin}/contact?submitted=true`:""}),h&&r.createElement("input",{type:"hidden",name:"recaptcha_token",value:g.current}),r.createElement(W.Ay,{container:!0,spacing:2},r.createElement(W.Ay,{item:!0,xs:12,md:4},r.createElement(ea.w,{name:sa.NAME,label:e("contact_form.fields.name"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:4},r.createElement(ea.w,{name:sa.EMAIL,label:e("contact_form.fields.email"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:4},r.createElement(ea.w,{name:sa.PHONE,label:e("contact_form.fields.phone"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:4},r.createElement(Zn.n,{name:sa.CATEGORY,label:e("contact_form.fields.category"),options:f,withTitle:!0}))),r.createElement(c.A,{my:"1em"},r.createElement(N.A,{id:"recommendation-box"},y)),r.createElement(W.Ay,{container:!0,spacing:2},r.createElement(W.Ay,{item:!0,xs:12,md:4},r.createElement(Zn.n,{name:sa.QUESTION,label:e("contact_form.fields.question"),options:v,withTitle:!0,onChange:e=>o.setValue(sa.SUBJECT,e.target.value)})),r.createElement(W.Ay,{item:!0,xs:12,md:4},r.createElement(ea.w,{name:sa.SUBJECT,label:e("contact_form.fields.subject"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:12},r.createElement(ea.w,{name:sa.DESCRIPTION,label:e("contact_form.fields.description"),inputProps:{maxLength:50},multiline:!0,rows:4})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(ea.w,{name:sa.LAST_FOUR_DIGITS,label:e("contact_form.fields.last_four_digits"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(Jn,{name:sa.PURCHASE_DATE,label:e("contact_form.fields.purchase_date")}),r.createElement("input",{type:"hidden",name:sa.PURCHASE_DATE,value:s||""})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(ea.w,{name:sa.POSTAL_CODE,label:e("contact_form.fields.postal_code"),inputProps:{min:0},type:"number"})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(ea.w,{name:sa.TICKET_NUMBER,label:e("contact_form.fields.ticket_number"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(ea.w,{name:sa.RESERVATION_NUMBER,label:e("contact_form.fields.reservation_number"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(Jn,{name:sa.TRAVEL_DATE,label:e("contact_form.fields.travel_date")}),r.createElement("input",{type:"hidden",name:sa.TRAVEL_DATE,value:d||""})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(ea.w,{name:sa.RFC,label:e("contact_form.fields.rfc"),inputProps:{maxLength:50}})),r.createElement(W.Ay,{item:!0,xs:12,md:3},r.createElement(ea.w,{name:sa.COMPANY_NAME,label:e("contact_form.fields.company_name"),inputProps:{maxLength:50}}))),r.createElement(c.A,{my:"1em"},r.createElement(de.A,{type:"submit",variant:"contained",color:"primary",size:"large",sx:{maxWidth:200,width:"100%"}},e("contact_form.submit"))))))};var xa=n(99134),fa=n(91983);fa.j.object().shape({isSamePerson:fa.j.boolean().required(),firstName:fa.j.string().required(),lastName:fa.j.string().required(),email:fa.j.string().email().required(),acceptRegion:fa.j.boolean().required()});let va=function(e){return e["30_DAYS"]="30_days",e.MONTHLY="monthly",e.ANNUAL="annual",e}({});const Aa={key:va["30_DAYS"],price:10,recurring:!1,hasDiscount:!0,discountPrice:4.95},ya={key:va.MONTHLY,price:0,recurring:!0,hasDiscount:!1},ba={key:va.ANNUAL,price:0,recurring:!1,hasDiscount:!1};var Ea=n(20889),wa=n(92728);function $a(e){return(0,S.Ay)("MuiCardActions",e)}(0,C.A)("MuiCardActions",["root","spacing"]);const _a=["disableSpacing","className"],ka=(0,k.Ay)("div",{name:"MuiCardActions",slot:"Root",overridesResolver:(e,t)=>{const{ownerState:n}=e;return[t.root,!n.disableSpacing&&t.spacing]}})((({ownerState:e})=>(0,d.A)({display:"flex",alignItems:"center",padding:8},!e.disableSpacing&&{"& > :not(style) ~ :not(style)":{marginLeft:8}})));var Ca=r.forwardRef((function(e,t){const n=(0,U.A)({props:e,name:"MuiCardActions"}),{disableSpacing:a=!1,className:r}=n,i=(0,u.A)(n,_a),o=(0,d.A)({},n,{disableSpacing:a}),l=(e=>{const{classes:t,disableSpacing:n}=e,a={root:["root",!n&&"spacing"]};return(0,$.A)(a,$a,t)})(o);return(0,f.jsx)(ka,(0,d.A)({className:(0,w.A)(l.root,r),ownerState:o,ref:t},i))}));const Sa=e=>{let{traveClubPlan:t,action:n}=e;const{t:a}=(0,B.useTranslation)(),i=e=>a(`travel_club_service.plans.${t.key}.${e}`),o=a(`travel_club_service.plans.${t.key}.properties`,{returnObjects:!0});return r.createElement(K,{sx:{flex:1,maxWidth:"368px",height:{xs:"auto",sm:"476px"},minHeight:"476px",display:"flex",flexDirection:"column",justifyContent:"space-between"}},r.createElement(ee,null,r.createElement(j.A,{sx:{height:{xs:"auto",sm:"55px"}}},r.createElement(c.A,{display:"flex",flexWrap:"wrap",justifyContent:"space-between",alignItems:"center",gap:1},r.createElement(N.A,{variant:"h3",color:"#3F2B56",fontFamily:"Gotham-Bold",fontSize:"24px",align:"center"},i("title")),r.createElement(c.A,{bgcolor:"#F7F7F7",px:2,py:1,borderRadius:"8px"},r.createElement(N.A,{variant:"h4",color:"#3F2B56",fontFamily:"Gotham-Bold",fontSize:"16px",align:"center"},a("travel_club_service.plans.coming_soon")))),t.recurring&&r.createElement(N.A,{variant:"body1",color:"#606E79",fontSize:"16px",lineHeight:"19.2px",mt:1},a("travel_club_service.plans.recurring_payment"))),r.createElement(An.A,{sx:{mt:3,mb:6}}),r.createElement(j.A,{spacing:2,pr:2},Array.isArray(o)&&o.map(((e,t)=>r.createElement(j.A,{key:t,direction:"row",spacing:1,alignItems:"center"},r.createElement(wa.A,{component:Ea.A,sx:{color:"#3F2B56",fontSize:"24px"}}),r.createElement(N.A,{component:"span",fontSize:"14px",lineHeight:"16.8px",color:"#302F2F"},r.createElement(B.Trans,{i18nKey:e,components:[r.createElement(N.A,{fontFamily:"Gotham-Medium",fontSize:"14px",lineHeight:"16.8px"})]}))))))),n&&r.createElement(Ca,{sx:{px:2,py:2}},r.createElement(de.A,{variant:"grey",fullWidth:!0,onClick:n,sx:{borderRadius:"4px",fontFamily:"Gotham-Bold",fontSize:"12px"}},i("button"))))},Fa=e=>{let{addedToCart:t,traveClubPlan:n,inAddons:a=!1,action:i}=e;const{t:o}=(0,B.useTranslation)(),l=e=>o(`travel_club_service.plans.${n.key}.${e}`),s=o(`travel_club_service.plans.${n.key}.properties`,{returnObjects:!0});return r.createElement(K,{sx:{mx:2,flex:1,height:{xs:"auto",sm:"536px"},minHeight:"536px",maxWidth:a?"560px":"368px",display:"flex",flexDirection:"column",alignItems:"items-center",bgcolor:a?"transparent":"#EF60A3",border:0}},a?null:r.createElement(c.A,{height:"60px",display:"flex",justifyContent:"center",alignItems:"center"},r.createElement(N.A,{variant:"h3",color:"white",fontFamily:"Gotham-Medium",fontSize:"18px",align:"center"},o("travel_club_service.plans.featured"))),r.createElement(K,{sx:{maxWidth:a?"560px":"368px",height:a?void 0:{xs:"auto",sm:"476px"},minHeight:a?void 0:"476px",display:"flex",flexDirection:"column",justifyContent:a?void 0:"space-between",bgcolor:"#3F2B56"}},r.createElement(ee,null,r.createElement(j.A,{justifyContent:"center",sx:{height:{xs:"auto",sm:"55px"}}},r.createElement(c.A,{display:"flex",flexWrap:{xs:"wrap",sm:"nowrap"},justifyContent:"center",alignItems:"center",gap:2},r.createElement(N.A,{variant:"h3",color:"white",fontFamily:"Gotham-Bold",fontSize:"24px",align:"center"},l("title")),n.hasDiscount&&r.createElement(c.A,{bgcolor:"#211134",px:2,py:1,borderRadius:"8px"},r.createElement(c.A,{display:"flex",gap:1,alignItems:"flex-end"},r.createElement(N.A,{color:"#F12859",fontFamily:"Gotham-Light",fontSize:"18px",align:"center",sx:{textDecoration:"line-through"}},"$",n.price),r.createElement(N.A,{color:"white",fontFamily:"Gotham-Medium",fontSize:"24px"},"$",n.discountPrice)),r.createElement(N.A,{variant:"h4",color:"white",fontFamily:"Gotham-Medium",fontSize:"12px",align:"center"},l("discount")))),n.recurring&&r.createElement(N.A,{variant:"body1",color:"#606E79",fontSize:"16px",lineHeight:"19.2px"},o("travel_club_service.plans.recurring_payment"))),r.createElement(An.A,{sx:{mt:3,mb:6,bgcolor:"white"}}),r.createElement(j.A,{spacing:2,pr:2},Array.isArray(s)&&s.map(((e,t)=>r.createElement(j.A,{key:t,direction:"row",spacing:1,alignItems:"center"},r.createElement(wa.A,{component:Ea.A,sx:{color:"white",fontSize:"24px"}}),r.createElement(N.A,{component:"span",fontSize:"14px",lineHeight:"16.8px",color:"white"},r.createElement(B.Trans,{i18nKey:e,components:[r.createElement(N.A,{fontFamily:"Gotham-Medium",fontSize:"14px",lineHeight:"16.8px"})]}))))))),i&&r.createElement(Ca,{sx:{px:2,py:2}},r.createElement(de.A,{variant:"contained",color:"primary",fullWidth:!0,onClick:i,sx:{borderRadius:"4px",fontFamily:"Gotham-Bold",fontSize:"12px",height:"44px !important"},disabled:t},t?o("travel_club_service.plans.added_to_cart"):l("button")))))},za=()=>{var e;const{t:t}=(0,B.useTranslation)(),{addServiceToCart:n,cart:a,openShoppingCart:i}=(0,hn.A)(),{location:o}=(0,Me.A)(),l=null==o||null===(e=o.services)||void 0===e?void 0:e.includes("travel_club_service"),s=a.items.some((e=>(null==e?void 0:e.type)===xa.C.TravelClub));return r.createElement(c.A,{bgcolor:"#F6F4F9",py:6},r.createElement(m.A,{maxWidth:"lg",sx:{position:"relative"}},r.createElement(c.A,{src:"/images/TravelClubPrice/travel-club-logo.svg",component:"img",alt:"Travel Club",position:"absolute",top:0,left:0,width:"148px",height:"34px",pl:2}),r.createElement(j.A,{spacing:5,pt:{xs:"40px",md:0}},r.createElement(j.A,{spacing:2,alignItems:"center"},r.createElement(N.A,{variant:"h2",color:"#3F2B56",fontFamily:"Gotham-Bold",fontSize:"32px",align:"center"},t("travel_club_service.plans.title")),r.createElement(N.A,{variant:"body1",color:"#302F2F",fontSize:"18px",textAlign:"center",lineHeight:"22px",maxWidth:"544px",mx:"auto"},t("travel_club_service.plans.description"))),r.createElement(D,{lgUp:!0},r.createElement(j.A,{spacing:5,justifyContent:"center",alignItems:"center"},r.createElement(Fa,{traveClubPlan:Aa,action:l?()=>{}:void 0}),r.createElement(Sa,{traveClubPlan:ya}),r.createElement(Sa,{traveClubPlan:ba}))),r.createElement(D,{lgDown:!0},r.createElement(c.A,{display:"flex",alignItems:"flex-end",justifyContent:"space-between"},r.createElement(Sa,{traveClubPlan:ya}),r.createElement(Fa,{traveClubPlan:Aa,action:l?()=>{}:void 0,addedToCart:s}),r.createElement(Sa,{traveClubPlan:ba}))),r.createElement(N.A,{variant:"body1",color:"#2D2F31",fontSize:"18px",textAlign:"left",lineHeight:"19.2px",fontFamily:"Gotham-Bold"},"* ",t("travel_club_service.plans.non_refundable")))))};n(64860);n(84035),n(98867);(function(e){return e.FromCBX="northbound",e.ToCBX="southbound",e})({}).FromCBX;let Ia=function(e){return e.Sedan="SEDAN",e.Suv="SUV",e.Transit="TRANSIT",e}({});Ia.Sedan,Ia.Suv,Ia.Transit;const Ma={getPriceConfig:"https://d21re3101rblr4.cloudfront.net/prod/wheels/pricing/config"},Ha=Rt.A.create();let Da=function(){function e(){this._endpoints={...Ma}}return e.prototype.getPriceConfig=async function(){return(await Ha.get(this._endpoints.getPriceConfig)).data.data},e}();const ja=()=>{const{0:e,1:t}=(0,r.useState)(null),{isDone:n,isLoading:a,setStatusLoading:i,setStatusDone:o,setStatusError:l}=(0,Nt.su)(),s=async()=>{i();try{const e=new Da,n=await e.getPriceConfig();n.zones.unshift({name:"cbx",display:"Cross Border Xpress"}),t(n),o()}catch(e){l(),console.error(e)}};return(0,r.useEffect)((()=>{s()}),[]),{pricingConfig:e,isDone:n,isLoading:a,fetchShuttleRoutes:s}};var Na=n(65467);function Ra(e){let{sx:t}=e;return r.createElement(c.A,{width:{xs:"100%",md:"400px"},sx:t},r.createElement(Na.A,{enlargedImagePosition:"over",smallImage:{src:"https://cbx-fe.s3.us-east-2.amazonaws.com/app/CBX-Map-Wheels.svg",isFluidWidth:!0},largeImage:{src:"https://cbx-fe.s3.us-east-2.amazonaws.com/app/CBX-Map-Wheels.svg",width:1200,height:1800}}))}const Ta="aBookWheels";function Ba(){const{t:e}=(0,B.useTranslation)();return r.createElement(c.A,{component:"section",bgcolor:"#F3F2F5",py:6},r.createElement(m.A,{maxWidth:"lg"},r.createElement(c.A,{display:"flex",gap:"4em",justifyContent:"space-between",flexDirection:{xs:"column",md:"row"}},r.createElement(j.A,{spacing:3,justifyContent:"center",maxWidth:{xs:"100%",md:"600px"}},r.createElement(N.A,{variant:"h2",color:"#3F2B56",fontFamily:"Gotham-Medium",fontSize:"32px",align:"left"},e("wheels_service.wheels_price.title")),r.createElement(N.A,{variant:"body1",color:"#302F2F",fontSize:"18px",textAlign:"left",lineHeight:"20px",mt:2,maxWidth:{xs:"100%",md:"488px"}},r.createElement(B.Trans,{i18nKey:"wheels_service.wheels_price.description_1"})),r.createElement(N.A,{variant:"body1",color:"#302F2F",fontSize:"18px",textAlign:"left",lineHeight:"20px",mt:2,maxWidth:{xs:"100%",md:"488px"}},e("wheels_service.wheels_price.description_2")),r.createElement(de.A,{id:Ta,variant:"contained",color:"primary",size:"large",sx:{maxWidth:"233px"},onClick:()=>(0,_e.navigate)("/#wheels")},e("wheels_service.wheels_price.button"))),r.createElement(Ra,null))))}var Pa=n(70691),La=n(16023),Oa=n(86798),Ga=n(33198),Wa=n(64137),Ua=n(43884);const qa=(0,k.Ay)(Pa.A)((e=>{let{theme:t}=e;return{[`&.${La.A.head}`]:{backgroundColor:"#F3F2F5",color:"#3F2A55",fontFamily:"Gotham-Bold"},[`&.${La.A.body}`]:{fontFamily:"Gotham-Medium"},fontSize:12,maxWidth:"100px"}})),Va=(0,k.Ay)(Oa.A)((e=>{let{theme:t}=e;return{"&:nth-of-type(even)":{backgroundColor:"#F3F2F5"},"&:last-child td, &:last-child th":{border:0}}})),Qa={[Ia.Sedan]:"wheels_service.wheels_price.routes.sedan",[Ia.Suv]:"wheels_service.wheels_price.routes.suv",[Ia.Transit]:"wheels_service.wheels_price.routes.transit"};function Xa(e){let{type:t,data:n}=e;const{t:a}=(0,B.useTranslation)();return r.createElement(j.A,{spacing:2,sx:{width:"100%",maxWidth:"365px"}},r.createElement(c.A,{display:"flex",justifyContent:"center",alignItems:"center",gap:1,mb:2},r.createElement("img",{src:`/images/WheelsPrice/${t}.png`,style:{height:85,backgroundSize:"cover"}}),r.createElement(N.A,{variant:"h3",color:"#3F2B56",fontFamily:"Gotham-Medium",fontSize:"1em",align:"left"},a(Qa[t]))),r.createElement(Ga.A,null,r.createElement(Wa.A,{"aria-label":"wheels table",size:"small"},r.createElement(Ua.A,null,n.map((e=>r.createElement(Va,{key:e.zone},r.createElement(qa,{component:"th",scope:"row",sx:{minWidth:"130px"}},e.zone),r.createElement(qa,{sx:{maxWidth:60,color:"#3F2A55 !important",fontFamily:"Gotham-Bold !important",textAlign:"end"}},0===e.price?"-":`$${e.price}`)," ")))))))}function Ka(){const{t:e}=(0,B.useTranslation)(),{routes:t}=function(){const{pricingConfig:e}=ja();return{routes:(0,r.useMemo)((()=>{const t={[Ia.Sedan]:[],[Ia.Suv]:[],[Ia.Transit]:[]};if(!e)return t;const{pricing:n,zones:a}=e;return n.forEach((e=>{var n;let{prices:r,zone:i}=e;const o=null===(n=a.find((e=>e.name===i)))||void 0===n?void 0:n.display;o&&r.forEach((e=>{let{vehicleType:n,price:a}=e;t[n].push({zone:o,price:a})}))})),Object.keys(t).forEach((e=>{t[e].sort(((e,t)=>e.zone.localeCompare(t.zone)))})),t}),[e])}}();return r.createElement(c.A,{component:"section",bgcolor:"white",py:6},r.createElement(m.A,{maxWidth:"lg"},r.createElement(j.A,{spacing:3},r.createElement(N.A,{variant:"h2",color:"#3F2B56",fontFamily:"Gotham-Medium",fontSize:"32px",align:"left"},e("wheels_service.wheels_price.routes.title")),r.createElement(N.A,{variant:"body1",color:"#302F2F",fontSize:"18px",textAlign:"left",lineHeight:"20px",mt:2},e("wheels_service.wheels_price.routes.description"))),r.createElement(j.A,{flexDirection:{xs:"column",md:"row"},justifyContent:"center",alignItems:"center",gap:3,mt:4},r.createElement(Xa,{data:t[Ia.Sedan],type:Ia.Sedan}),r.createElement(Xa,{data:t[Ia.Transit],type:Ia.Transit}),r.createElement(Xa,{data:t[Ia.Suv],type:Ia.Suv}))))}function Ya(){return r.createElement(r.Fragment,null,r.createElement(Ba,null),r.createElement(Ka,null))}var Ja=n(38267),Za=n(37384),er=n(19407),tr=n(3474),nr=Ja.AH`
    ${er.$_.sm`
      display: none;
    `};
  `,ar=Ja.AH`
  display: none;
  ${er.$_.sm`
    display: flex;
  `};
`,rr=Ja.AH`
    margin-left:0;
    padding-left:0;
    list-style-type:none;
  `,ir=Ja.AH`
  &:hover{color: ${tr.NG}; text-decoration:underline;}
  text-decoration:underline;
  color: ${tr.NG};
`,or=e=>{let{highlight:t}=e;return Ja.AH`
    font-size: ${(0,er.D0)("12px")};
    line-height: ${(0,er.D0)("20px")};
    color: ${tr.UE};
    ${t&&Ja.AH`
    color: ${tr.NG};
    `}
  `},lr=(Ja.AH`
    margin-bottom: 35px;
    margin-top: 10px;
    font-size: ${(0,er.D0)("10px")};
    color: ${tr.OW};
  `,Ja.AH`
    margin-bottom: 25px;
    margin-top: 50px;
    font-size: ${(0,er.D0)("20px")};
    line-height: ${(0,er.D0)("26px")};
    color: ${tr.NG};
    ${er.$_.sm`
      margin-top: 60px;
    `};
  `),sr=Ja.AH`
    margin-bottom: 20px;
    font-size: ${(0,er.D0)("16px")};
    line-height: ${(0,er.D0)("22px")};
    color: ${tr.OW};
  `,cr=Ja.AH`
    font-size: ${(0,er.D0)("16px")};
    line-height: ${(0,er.D0)("26px")};
    color: ${tr.UE};
    ${er.$_.sm`
      font-size: ${(0,er.D0)("14px")};
      line-height: ${(0,er.D0)("26px")};
    `};
  `,mr=Ja.AH`
    margin-bottom: 35px;
    font-size: ${(0,er.D0)("16px")};
    line-height: ${(0,er.D0)("26px")};
    color: ${tr.UE};
    ${er.$_.sm`
      font-size: ${(0,er.D0)("14px")};
      line-height: ${(0,er.D0)("22px")};
    `};
  `,dr=Ja.AH`
    position: relative;
    width: 100%;
    overflow: hidden;
  `,ur=Ja.AH`
    position: relative;
    overflow: hidden;
    width: 100%;
    top: 0;
    background-color: ${tr.Jt};
    height: auto;
    margin-bottom:20px;
    padding-bottom: 30px;
    ${er.$_.sm`
      margin-bottom:0px;
      padding-bottom: 0px;
    `};
  `,pr=Ja.AH`
    display:none;
    margin-bottom:30px;
    ${er.$_.sm`
      display:block;
    `};
    position: relative;
    width: 100%;
    height: 233px;
    border-style: solid;
    border-width: 233px 100vw 0 0;
    border-color: ${tr.Jt} transparent transparent transparent;
  `,gr={en:{title:"Crossing through CBX offers several advantages to passengers traveling through the Tijuana International Airport:",description:[r.createElement("ul",null,r.createElement("li",null,"Access to 40 destinations including cities such as Mexico City, Guadalajara, Monterrey, Querétaro, Puebla, Zacatecas, Morelia and beach destinations such as La Paz, San José del Cabo, Puerto Vallarta, Puerto Escondido, Cancun, Ixtapa, Loreto, among many others."),r.createElement("li",null,"Extensive connectivity through 4 commercial airlines; Aeroméxico, Calafia, Viva Aerobus and Volaris which operate routes to and from the Tijuana International Airport with a monthly average of 6000 flights."),r.createElement("li",null,"Savings of up to 50% on airfares to Mexican destinations compared to flights from other Southern California airports."),r.createElement("li",null,"A fast, easy and safe border crossing, without having to leave the Tijuana International Airport, making it a practical alternative to crossing through the traditional port of entries."),r.createElement("li",null,"Technology and innovation that makes the crossing process between Mexico and the United States a unique and modern experience, including the possibility of making your travel touchless, with the safety and well-being of passengers as a key priority."),r.createElement("li",null,"An airport terminal designed by the Legorreta architectural firm that offers a warm atmosphere to passengers, wide open spaces and access to an array of services such as airline counters, shuttle service, car rentals, Starbucks, Wetzel's Pretzels, food truck area and currency exchange."))],tip:"For more details, visit the ",tiptext:"Services page",tiplink:"/en/services",countrylang:"United States",imgsmall:"https://cbx-fe.s3.us-east-2.amazonaws.com/api-uploads/CBX-MAPA-40-destinos-julio-2023-ENG.png",imglarge:"https://cbx-fe.s3.us-east-2.amazonaws.com/api-uploads/CBX-MAPA-40-destinos-julio-2023-ENG.png"},es:{title:"Cruzar por CBX ofrece varias ventajas a los pasajeros que viajan a través del Aeropuerto Internacional de Tijuana:",description:[r.createElement("ul",null,r.createElement("li",null,"Acceso a 40 destinos incluyendo ciudades como Ciudad de México, Guadalajara, Monterrey, Querétaro, Puebla, Zacatecas, Morelia y destinos de playa como La Paz, San José del Cabo, Puerto Vallarta, Puerto Escondido, Cancún, Ixtapa, Loreto, entre muchos otros."),r.createElement("li",null,"Amplia conectividad a través de 4 aerolíneas comerciales; Aeroméxico, Calafia, Viva Aerobus y Volaris que operan rutas desde y hacia el Aeropuerto Internacional de Tijuana con un promedio mensual de 6000 vuelos."),r.createElement("li",null,"Ahorro de hasta un 50% en tarifas aéreas hacia destinos mexicanos en comparación con vuelos desde otros aeropuertos del sur de California."),r.createElement("li",null,"Un cruce fronterizo ágil, cómodo y seguro, sin necesidad de salir del Aeropuerto Internacional de Tijuana, que constituye una alternativa práctica al cruce por las garitas convencionales de San Ysidro y Mesa de Otay."),r.createElement("li",null,"Tecnología e innovación que hacen del proceso de cruce entre México y Estados Unidos una experiencia única e inteligente, incluso con la posibilidad de hacerla libre de contacto, teniendo como prioridad la seguridad y bienestar de los pasajeros."),r.createElement("li",null,"Una terminal aeroportuaria diseñada por el despacho arquitectónico Legorreta que ofrece una atmósfera cálida a los pasajeros, espacios amplios y servicios complementarios para su viaje; entre ellos, mostradores de aerolíneas, servicio de shuttle, arrendadoras de auto, Starbucks, Wetzel´s Pretzels, área de food trucks y casa de cambio."))],tip:"Para conocer más detalles, visita la ",tiptext:"página de servicios",tiplink:"/es/services",countrylang:"Estados Unidos",imgsmall:"https://cbx-fe.s3.us-east-2.amazonaws.com/api-uploads/CBX-MAPA-40-destinos-julio-2023-ESP.png",imglarge:"https://cbx-fe.s3.us-east-2.amazonaws.com/api-uploads/CBX-MAPA-40-destinos-julio-2023-ESP.png"}};const hr=Ja.Ay.div`${dr}`,xr=Ja.Ay.div`${ur}`,fr=(Ja.Ay.div`${pr}`,(0,Ja.Ay)(Za.A)`${lr};`,(0,Ja.Ay)(Za.A)`${sr};`,Ja.Ay.ul`${rr};`,Ja.Ay.li`${or};`,Ja.Ay.div`${nr}`),vr=Ja.Ay.div`${ar}`;Ja.Ay.div`${cr}`,Ja.Ay.div`${mr}`,Ja.Ay.a`${ir}`;var Ar=e=>{let{locale:t,mapImage:n}=e;const{title:a,description:i,tip:o,tiplink:l,tiptext:s,countrylang:c,imgsmall:m,imglarge:d}=gr[t];return r.createElement(hr,null,r.createElement(xr,null,r.createElement("div",{className:"container"},r.createElement(fr,{className:"row"},r.createElement("div",{className:"col-12"},r.createElement("img",{src:n,width:"100%",alt:"Tijuana airport flights"}))),r.createElement(vr,{className:"row"},r.createElement("div",{className:"col-12"},r.createElement("img",{src:n,width:"100%",alt:"Tijuana airport flights"}))))))};var yr=function(e){function t(){var t;return(t=e.call(this)||this).state={loaded:!1,chartData:!1},t}(0,s.A)(t,e);var n=t.prototype;return n.componentDidMount=function(){Rt.A.get(`https://content.crossborderxpress.com/charts?id=${this.props.chartId}`).then((e=>{var t,n;e.data&&Array.isArray(e.data)&&e.data.length>0?this.setState({chartData:(t=e.data[0],n=this.props.locale,{widgetType:"chart",key:(0,T.i7)(t,"key"),mapImage:(0,T.i7)(t,"mapImage.url"),locale:n}),loaded:!0}):this.setState({loaded:!0})}))},n.render=function(){const{loaded:e,chartData:t}=this.state;return e&&t?r.createElement(Ar,Object.assign({locale:this.props.locale},t)):r.createElement(r.Fragment,null)},t}(r.Component),br=n(19772),Er=e=>{let{disableButton:t}=e;return Ja.AH`
  margin-top: 48px;
  padding-top: 100px;
  padding-bottom: 100px;
`},wr=Ja.AH`
  font-size: ${(0,er.D0)(24)};
  margin-bottom: 30px;
  color: ${tr.Qt};
`,$r=(Ja.AH`
  font-size: ${(0,er.D0)(14)};
  line-height: ${(0,er.D0)(22)};
`,Ja.AH`
  margin-top: 32px;
  display: flex;
  flex-direction: row;
  justify-content: center;
  width: 100%;
`),_r=(Ja.AH`
  border: 0;
  width: 100%;
  border-bottom: 1px solid #000;
`,Ja.AH`
  font-size: ${(0,er.D0)(10)};
`,Ja.AH`
  background-color: ${tr.pc};
  padding: 8px 32px;
  margin-bottom: 30px;
  border-radius: 5px;
`),kr=(Ja.AH`
    display: flex;
    justify-content: center;
    align-items: center;
    flex: 0 0 100px;
    height: 32px;
    background-color: ${tr.NG};
  `,n(32522)),Cr=n(44269);const Sr=Ja.Ay.div`${$r}`,Fr={background:"#FEFEFE",borderRadius:5,height:40,fontSize:14,paddingLeft:16,paddingRight:16,border:"none"};var zr=e=>{const{data:t,translations:n,handleChange:a,areaHandler:i,handleSubmit:o,disableButton:l,label:s}=e,{name:c,surnames:m,postalcode:d,email:u,subject:p,comment:g,subjectOptions:h}=t;return r.createElement("div",{className:"container"},r.createElement("div",{className:"row"},r.createElement("div",{className:"col-xs-12 col-sm-5 "},r.createElement(Cr.A,{placeHolder:`${n.name}`,label:`${n.name}`,value:c.value,onChange:a,name:"name",status:c.status,isRequired:!0,labelPosition:"top",style:Fr})),r.createElement("div",{className:"col-xs-12 col-sm-6 offset-md-1"},r.createElement(Cr.A,{placeHolder:`${n.surnames}`,label:n.surnames,value:m.value,name:"surnames",status:m.status,isRequired:!0,labelPosition:"top",style:Fr,onChange:a})),r.createElement("div",{className:"col-xs-12 col-sm-5"},r.createElement(Cr.A,{placeHolder:`${n.postalcode}`,label:n.postalcode,value:d.value,name:"postalcode",status:d.status,labelPosition:"top",style:Fr,onChange:a})),r.createElement("div",{className:"col-xs-12 col-sm-6 offset-md-1"},r.createElement(Cr.A,{placeHolder:`${n.email}`,label:n.email,value:u.value,name:"email",status:u.status,labelPosition:"top",style:Fr,onChange:a})),r.createElement("div",{className:"col-xs-12 col-sm-5"},r.createElement(kr.A,{onChange:i,options:h,value:p.value,name:n.subject,hasBlackTheme:!0,labelPosition:"top",style:Fr})),r.createElement("div",{className:"col-xs-12 col-sm-12"},r.createElement(Cr.A,{type:"area",label:n.question_label,value:g.value,name:"comment",status:g.status,labelPosition:"top",style:{...Fr,width:"100%",height:98,maxHeight:98,paddingTop:8,paddingBottom:8},onChange:a}),r.createElement(Sr,null,r.createElement("button",{id:s,disabled:l,style:{width:"fit-content",height:52,paddingLeft:64,paddingRight:64,backgroundColor:"#DE69A1",color:"#FCFCFC",outline:"none",border:"none",borderRadius:5,opacity:l?.7:1,cursor:l?"default":"pointer"},onClick:e=>{e.preventDefault(),o()}},n.send)))))},Ir={en:{title:"Thank you for contacting us",instruction:"Send us any comment, question or suggestion. We are here to help.",name:"First Name",surnames:"Last Name",postalcode:"Zip Code",email:"Email address",question:"Question / Comment",question_label:"Write here your question",subject:"My question / comment is related to",send:"Send",subjects:[{name:"Select an option",value:""},{name:"Tickets",value:"Tickets"},{name:"Requirements to use CBX",value:"Requirements to use CBX"},{name:"Services",value:"Services"},{name:"Promos",value:"Promos"},{name:"Jobs at CBX",value:"Jobs at CBX"},{name:"Advertising & sales",value:"Advertising & sales"},{name:"I want to become a vendor",value:"I want to become a vendor"},{name:"Others",value:"Others"}]},es:{title:"Gracias por contactarnos",instruction:"Envíanos tu comentario, duda o sugerencia. Estamos para servirte.",name:"Nombre",surnames:"Apellidos",postalcode:"Código Postal",email:"Correo electrónico",question:"Pregunta",question_label:"Escribe aquí tu pregunta",subject:"Mi asunto está relacionado con",send:"Enviar",subjects:[{name:"Selecciona una opción",value:""},{name:"Boletos",value:"Boletos"},{name:"Requerimientos de cruce",value:"Requerimientos de cruce"},{name:"Servicios que ofrece CBX",value:"Servicios que ofrece CBX"},{name:"Promociones",value:"Promociones"},{name:"Empleos en CBX",value:"Empleos en CBX"},{name:"Publicidad y ventas",value:"Publicidad y ventas"},{name:"Conviértete en socio comercial",value:"Conviértete en socio comercial"},{name:"Otro",value:"Otro"}]}};const Mr=Ja.Ay.div`${Er}`,Hr=(0,Ja.Ay)(Za.A)`${wr}`,Dr=Ja.Ay.div`${_r}`,jr=(e,t)=>{switch(e){case"text":case"textarea":return t.replace(/^\s+$/gi,"").length>=2;case"tel":return/^[+#*\\[\]]*([0-9]*){6,45}$/.test(t)&&t.length>=8;case"email":return t.match(/^([\w.%+-]+)@([\w-]+\.)+([\w]{2,})$/i);default:return!1}};let Nr=function(e){function t(t){var n;return(n=e.call(this,t)||this).areaHandler=e=>{const{value:t}=e.target,a=Object.assign({},n.state),{form:r}=n.state;n.setState(Object.assign(a,{form:{...r,subject:{value:t,status:1}}}),n.formProgress)},n.handleChange=e=>{const{target:{name:t,value:a,type:r}}=e,i=Object.assign({},n.state),{form:o}=n.state;Object.assign(i,{form:{...o,[t]:{value:a,status:jr(r,a)?1:2}}}),n.setState(i,n.formProgress)},n.sendData=()=>{const{endPoint:e}=n.props,{form:t}=n.state,{name:{value:a},surnames:{value:r},postalcode:{value:i},email:{value:o},subject:{value:l},comment:{value:s}}=t;(0,br.Dd)({category:"Contact Page",action:"Send Button",label:"Send Button Clicked"}),Rt.A.post(e,JSON.stringify({name:a,surnames:r,postalcode:i,email:o,subject:l,comment:s})).then((e=>{let{data:t}=e;t.error||((0,br.Dd)({category:"Contact Page",action:"Send Contact Form Success",label:"Send Contact Form Success"}),n.setState({...n.initialState,success:!0}))})).catch((()=>{(0,br.Dd)({category:"Contact Page",action:"Send Contact Form Error / Failed",label:"Contact Form Error"}),n.setState({error:!0})}))},n.formProgress=()=>{const{currentProgress:e,form:t}=n.state,a=n.requiredField.reduce(((e,n)=>{const a=t[n].status;return e+(1===a?1:0)}),0),r=a/n.requiredField.length,i=r<1;r!==e&&n.setState({currentProgress:r,disableButton:i})},n.initialState={success:!1,error:!1,translations:(0,T.i7)(Ir,t.locale),currentProgress:0,disableButton:!0,form:{name:{value:"",statu:0},surnames:{value:"",status:0},postalcode:{value:"",status:0},email:{value:"",status:0},subject:{value:"",status:0},comment:{value:"",status:0},subjectOptions:(0,T.i7)(Ir,`${t.locale}.subjects`,[]).map((e=>({name:e.name,value:e.value})))}},n.state=Object.assign({},n.initialState),n.requiredField=["name","email","subject","comment"],n}(0,s.A)(t,e);var n=t.prototype;return n.onSubmit=function(e){e.preventDefault();const{formActive:t}=this.state;t||this.setState({formActive:!0,disableButton:!0}),this.sendData()},n.renderSuccessMessage=function(){const{successLabel:e}=this.props;return r.createElement(Dr,{className:"col-12"},e)},n.renderErrorMessage=function(){const{errorLabel:e}=this.props;return r.createElement(Dr,{className:"col-12"},e)},n.render=function(){const{error:e,success:t,form:n,translations:a,disableButton:i}=this.state,{title:o,instruction:l,containerId:s,label:c}=this.props;return r.createElement("div",{id:s,style:{backgroundColor:"#F3F2F5"}},r.createElement(Mr,{className:"container"},r.createElement("form",{onSubmit:e=>this.onSubmit(e)},r.createElement("div",{className:"row"},r.createElement("div",{className:"col-md-12"},r.createElement(Hr,{tag:"h2",className:"cbx-bold",style:{paddingLeft:40,paddingRight:40,color:"#272031",fontSize:30,fontFamily:"Gotham-Bold",textAlign:"center"}},o),r.createElement(Hr,{tag:"h3",style:{paddingLeft:40,paddingRight:40,color:"#272031",fontSize:20,fontFamily:"Gotham-Book",textAlign:"center"}},l),e&&this.renderErrorMessage(),t&&this.renderSuccessMessage(),r.createElement(zr,{translations:a,areaHandler:e=>this.areaHandler(e),handleChange:e=>this.handleChange(e),handleSubmit:this.sendData,disableButton:i,data:n,label:c}))))))},t}(r.PureComponent);var Rr=Nr,Tr=n(12928),Br={en:{name:"Name",email:"E-Mail",phone:"Phone Number",area:"Which area would you like to work?",send:"Send",sending:"Sending...",selectOption:"Select an option",your:"Your",jobs:[{name:"Select an option...",value:""},{name:"Administration",value:"Administration"},{name:"Operations",value:"Operations"},{name:"Customer Service",value:"Customer Service"},{name:"Promoter",value:"Promoter"},{name:"Other",value:"Other"}],error:"There was an error proccessing your message, please trying again later.",success:"Your message has been sent, we will keep in touch soon."},es:{name:"Nombre",email:"E-Mail",phone:"Télefono",area:"¿En qué área te interesa trabajar?",send:"Enviar",sending:"Enviando...",selectOption:"Selecciona una opción",your:"Tú",jobs:[{name:"Selecciona una opción...",value:""},{name:"Administración",value:"Administration"},{name:"Operaciones",value:"Operations"},{name:"Atención al cliente",value:"Customer Service"},{name:"Promotoría",value:"Promoter"},{name:"Otro",value:"Other"}]}},Pr=Ja.AH`
    margin-top: 50px;
    margin-bottom: 30px;
  `,Lr=Ja.AH`
    font-size: ${(0,er.D0)(24)};
    margin-bottom: 30px;
  `,Or=Ja.AH`
    font-size: ${(0,er.D0)(14)};
    line-height: ${(0,er.D0)(22)};
  `,Gr=Ja.AH`
    margin-top: 10px;
    display: flex;
    flex-direction: row;
    justify-content: flex-end;
    width: 100%;
  `,Wr=(Ja.AH`
    border: 0;
    width: 100%;
    border-bottom: 1px solid #000;
  `,Ja.AH`
    font-size: ${(0,er.D0)(10)};
  `,Ja.AH`
    background-color: #E8E68D;
    padding: 8px 32px;
    margin-bottom: 30px;
  `);const Ur=(0,Ja.Ay)(Za.A)`${Lr}`,qr=Ja.Ay.div`${Or}`,Vr=Ja.Ay.div`${Pr}`,Qr=Ja.Ay.div`${Gr}`,Xr=Ja.Ay.div`${Wr}`,Kr=(e,t)=>{switch(e){case"text":return t.replace(/^\s+$/gi,"").length>=2;case"tel":return/^[+#*\\[\]]*([0-9]*){6,45}$/.test(t)&&t.length>=8;case"email":return t.match(/^([\w.%+-]+)@([\w-]+\.)+([\w]{2,})$/i)}return!1};let Yr=function(e){function t(t){var n;return(n=e.call(this,t)||this).handleChange=n.handleChange.bind(n),n.areaHandler=n.areaHandler.bind(n),n.submit=n.submit.bind(n),n.initialState={name:{value:"",status:0},email:{value:"",status:0},phone:{value:"",status:0},area:{value:"",status:0},currentProgress:0,disableButton:!0,formActive:!1,jobOptions:(0,T.i7)(Br,`${t.locale}.jobs`,{}).map((e=>({name:e.name,value:e.value}))),translations:(0,T.i7)(Br,t.locale),success:!1,error:!1},n.state=Object.assign({},n.initialState),n.requiredField=["name","email","phone","area"],n.nameRef=r.createRef(),n.emailRef=r.createRef(),n.phoneRef=r.createRef(),n}(0,s.A)(t,e);var n=t.prototype;return n.handleChange=function(e){const{target:{name:t,value:n,type:a}}=e,r={};Object.assign(r,{[t]:{value:n,status:Kr(a,n)?1:2}}),this.setState(r,this.formProgress)},n.areaHandler=function(e){const{value:t}=e.target;this.setState({area:{value:t,status:1}},this.formProgress)},n.formProgress=function(){const{currentProgress:e}=this.state,t=this.requiredField.reduce(((e,t)=>{const{[t]:{status:n}}=this.state;return e+(1===n?1:0)}),0),n=t/this.requiredField.length,a=n<1;n!==e&&this.setState({currentProgress:n,disableButton:a})},n.submit=function(e){e.preventDefault();const{formActive:t}=this.state;t||(this.setState({formActive:!0,disableButton:!0}),this.sendForm())},n.sendForm=function(){const{endPoint:e}=this.props,{name:{value:t},email:{value:n},phone:{value:a},area:{value:r}}=this.state;Rt.A.post(e,JSON.stringify({name:t,email:n,phone:a,content:r})).then((e=>{let{data:t}=e;t.error||this.setState({...this.initialState,success:!0})})).catch((e=>{console.log(e),this.setState({...this.initialState,error:!0})}))},n.renderForm=function(){const{name:e,email:t,phone:n,area:a,disableButton:i,formActive:o,jobOptions:l,translations:s}=this.state;return r.createElement(r.Fragment,null,r.createElement(Cr.A,{placeHolder:`${s.name}`,label:s.name,reference:this.nameRef,onChange:this.handleChange,value:e.value,name:"name",status:e.status}),r.createElement(Cr.A,{placeHolder:`${s.email}`,label:s.email,reference:this.emailRef,onChange:this.handleChange,value:t.value,name:"email",type:"email",status:t.status}),r.createElement(Cr.A,{placeHolder:`${s.phone}`,label:s.phone,reference:this.phoneRef,onChange:this.handleChange,value:n.value,name:"phone",type:"tel",status:n.status}),r.createElement(kr.A,{options:l,value:a.value,onChange:this.areaHandler,name:s.area,hasBlackTheme:!0}),r.createElement(Qr,null,r.createElement(Tr.A,{className:"cbx-regular",cancelLabel:s.sending,continueLabel:s.send,buyLabel:s.send,buttonAction:this.submit,isCancel:o,disableButton:i})))},n.renderSuccessMessage=function(){const{successLabel:e}=this.props;return r.createElement(Xr,{className:"col-12"},e)},n.renderErrorMessage=function(){const{errorLabel:e}=this.props;return r.createElement(Xr,{className:"col-12"},e)},n.render=function(){const{title:e,content:t}=this.props,{error:n,success:a}=this.state;return r.createElement(Vr,{className:"container"},r.createElement("div",{className:"row"},r.createElement("div",{className:"col-md-12"},r.createElement(Ur,{tag:"h3",className:"cbx-bold"},e)),n&&this.renderErrorMessage(),a&&this.renderSuccessMessage(),r.createElement("div",{className:"col-md-8"},r.createElement(qr,{dangerouslySetInnerHTML:{__html:t}})),r.createElement("div",{className:"col-md-4"},this.renderForm())))},t}(r.PureComponent);Yr.defaultProps={locale:"en",errorLabel:"There was an error",successLabel:"Message successfully sent"};var Jr=Yr,Zr=Ja.AH`
    display: none;
    position: relative;
    width: 100%;
    height: 0;
    z-index: -1;

    ${er.$_.switchHeaderToDesktop`
      display: block;
    `};
  `,ei=e=>{let{backgroundColor:t,height:n}=e;return Ja.AH`
    position: absolute;
    width: 100%;
    top: 0;
    background-color: ${t||tr.Jt};
    height: ${Math.max(n-233,0)}px;
  `},ti=e=>{let{backgroundColor:t,height:n}=e;return Ja.AH`
    position: absolute;
    width: 0;
    height: 0;
    border-style: solid;
    border-width: 233px 100% 0 0;
    border-color: ${t||tr.Jt} transparent transparent transparent;
    top: ${Math.max(n-233,0)}px;
  `};const ni=Ja.Ay.div`${Zr}`,ai=Ja.Ay.div`${ei}`,ri=Ja.Ay.div`${ti}`;var ii=e=>{let{height:t,backgroundColor:n}=e;return r.createElement(ni,null,r.createElement(ai,{height:t,backgroundColor:n}),r.createElement(ri,{backgroundColor:n,height:t}))},oi=Ja.AH`
    margin-top: 50px;
    margin-bottom: 30px;
  `,li=(Ja.AH`
    font-size: ${(0,er.D0)(24)};
    margin-bottom: 30px;
  `,Ja.AH`
    font-size: ${(0,er.D0)(14)};
    line-height: ${(0,er.D0)(22)};
  `,n(71614)),si=Ja.AH`
  cursor: pointer;
  display:inline-block;
  padding:5px 12px;
  margin-bottom:5px;
  margin-right:10px;
  border: 1px solid ${tr.hr};
  &:hover{
    background-color:${tr.hr};
    color:${tr.UE} !important;
  }
  ${er.$_.md`
    margin-bottom:0px;
    padding:6px 25px;
  `};
  border-radius:4px;
  font-size: ${(0,er.D0)("14px")};
  color:${tr.hr} !important;
  `;const ci=(0,Ja.Ay)(_e.Link)`${si}`;var mi=e=>{let{titlebutton:t,link:n,activebutton:a}=e;return r.createElement(ci,{className:"cbx-bold",activebutton:a,to:n},t)},di=Ja.AH`
  margin-top:20px;
  padding-left:26px;
  padding-right:26px;
  ${er.$_.md`
    padding-left:0px;
    padding-right:0px;
  `};
  `,ui=Ja.AH`
  font-size: ${(0,er.D0)("18px")};
  margin-bottom:20px;
  display:block;
  ${er.$_.md`
    font-size: ${(0,er.D0)("24px")};
    margin-bottom:30px;
  `};
  color:${tr.hr} !important;
  `,pi={en:{title:"Topics"},es:{title:"Temas"}};const gi=Ja.Ay.a`
  ${ui};
`,hi=Ja.Ay.div`
${di};
`;var xi=e=>{let{items:t,locale:n}=e;const{title:a}=(0,T.i7)(pi,`${n}`);return r.createElement(hi,null,r.createElement("div",{className:"row"},r.createElement("div",{className:"col-12 offset-md-1"},r.createElement(gi,{className:"cbx-bold"},a)),r.createElement("div",{className:"col-12 offset-md-1"},t.map((e=>r.createElement(mi,Object.assign({key:e.title},e)))))))},fi=n(5556),vi=n.n(fi);const Ai={0:"Enero",1:"Febrero",2:"Marzo",3:"Abril",4:"Mayo",5:"Junio",6:"Julio",7:"Agosto",8:"Septiembre",9:"Octubre",10:"Noviembre",11:"Diciembre"},yi=["January","February","March","April","May","June","July","August","September","October","November","December"],bi=e=>{let{date:t,locale:n}=e;const a=new Date(t);switch(n){case"en":return`${yi[a.getMonth()]} ${a.getDate()} ${a.getFullYear()}`;case"es":return`${a.getDate()} de ${Ai[a.getMonth()]} ${a.getFullYear()}`;default:return`${a.toDateString()}`}};bi.propTypes={date:vi().string,locale:vi().string};const Ei=Ja.Ay.div`${li.A.container}`,wi=Ja.Ay.div`${li.A.review}`,$i=Ja.Ay.div`${li.A.content}`,_i=(0,Ja.Ay)(Za.A)`${li.A.maintitle}`,ki=Ja.Ay.div`${li.A.image}`,Ci=Ja.Ay.a`${li.A.back}`,Si=Ja.Ay.div`${li.A.extratools}`;(0,Ja.Ay)(Za.A)`${li.A.datetext}`;var Fi=e=>{let{backtext:t,locale:n,title:a,content:i,review:o,tags:l,image:s}=e;const c=l.map((e=>({titlebutton:(0,T.i7)(e,`title_${n}`),key:(0,T.i7)(e,"key"),link:`/${n}/experience${e.slug}`})));return r.createElement(Ei,{className:"container"},r.createElement("div",{className:"row"},r.createElement("div",{className:"col-12"},r.createElement(_i,{className:"cbx-bold"},a),r.createElement(ki,null,r.createElement(R.A,{fluid:s})))),r.createElement("div",{className:"row"},r.createElement("div",{className:"col-md-10 offset-md-1"},r.createElement(wi,null,r.createElement(te.A,{content:o,className:"review cbx-bold"})),r.createElement($i,null,r.createElement(te.A,{content:i,className:"content"})))),r.createElement(xi,{items:c,locale:n}),r.createElement(Si,{className:"row"},r.createElement("div",{className:"col-md-10 offset-md-1"},r.createElement(Ci,{href:`/${n}/experience`},t))))},zi={en:{backtext:"Back"},es:{backtext:"Regresar"}};const Ii=Ja.Ay.div`${oi}`;var Mi=function(e){function t(t){var n;return(n=e.call(this,t)||this).state={translations:(0,T.i7)(zi,t.locale)},n}return(0,s.A)(t,e),t.prototype.render=function(){const{title:e,date:t,review:n,locale:a,image:i,content:o,tags:l,url:s}=this.props,{translations:{backtext:c}}=this.state;return r.createElement(Ii,{className:"container"},r.createElement(Fi,{title:e,tags:l,review:n,locale:a,backtext:c,content:o,image:i,url:s,date:t}))},t}(r.PureComponent);function Hi(e){let{groupId:t,title:n,subtitle:i}=e;const{i18n:{language:o}}=(0,a.useTranslation)(),{activeTag:l,setActiveTag:s}=jt();return r.createElement(_e.StaticQuery,{query:"1854918980",render:e=>{if(!t)return null;const a=e.allStrapiExperiencecategories.edges.map((e=>{let{node:t}=e;return t})).filter((e=>e.group_id===t));return r.createElement(c.A,{display:"flex",minHeight:"233px",bgcolor:"#3F2B56",sx:{backgroundImage:"url(/images/Hero/deco.svg)",backgroundRepeat:"repeat",backgroundPosition:"center"}},r.createElement(m.A,{maxWidth:"lg",sx:{flex:1,padding:"1rem",display:"flex",flexDirection:"column",justifyContent:"center"}},r.createElement(N.A,{variant:"h1",color:"white",fontFamily:"Gotham-Bold",fontSize:{xs:"32px",lg:"42px"}},n),r.createElement(N.A,{variant:"subtitle1",color:"white",fontFamily:"Gotham-Light",fontSize:{xs:"12px",lg:"16px"}},i),r.createElement(c.A,{display:"flex",mt:"2rem",gap:1,flexWrap:"wrap"},r.createElement(vn.A,{label:"es"===o?"Todas":"All",color:"primary",variant:null===l?"filled":"outlined",onClick:()=>s(null)}),a.map((e=>{const t="es"===o?e.category_es:e.category_en;return r.createElement(vn.A,{key:e.id,label:t,color:"primary",variant:l===t?"filled":"outlined",onClick:()=>s(l===t?null:t)})})))))}})}function Di(e){let{groupId:t,title:n,subtitle:a}=e;return r.createElement(Hi,{groupId:t,title:n,subtitle:a})}var ji=n(98200),Ni=n(9513),Ri=Ja.AH`
    display: flex;
    flex: 1;
    border-bottom: 1px solid ${tr.mR};
    cursor: pointer;
  `,Ti=Ja.AH`
    display: block;
    font-size: ${(0,er.D0)("14px")};
    color: ${tr.Uv};
    padding: 8px 0;
    flex: 1;

    ${er.$_.sm`
      font-size: ${(0,er.D0)("20px")};
    `}
  `,Bi=e=>Ja.AH`
    display: block;
    overflow: hidden;
    transition: all 0.3s ease-out;
    will-change: auto;
    max-height: 0;

    ${e.isActive&&Ja.AH`
      will-change: max-height;
      transition: max-height 0.3s ease-in-out;
      max-height: 100%;
    `};
  `,Pi=e=>{let{isActive:t}=e;return Ja.AH`
    transform: translate3d(0, 30px, 0);
    transition: all 0.3s ease-out;
    will-change: auto;
    padding: 16px 0;
    font-size: ${(0,er.D0)("14px")};
    opacity: 0;

    ${t&&Ja.AH`
      will-change: transform, opacity;
      opacity: 1;
      transition: opacity 0.25s ease-out, transform 0.25s ease-out;
      transform: translate3d(0, 0, 0);
    `};

    ${er.$_.sm`
      font-size: ${(0,er.D0)("16px")};
    `}
  `},Li=e=>{let{isActive:t}=e;return Ja.AH`
    display: flex;
    position: relative;
    align-self: center;
    width: 32px;
    height: 32px;
    transition: all ease-in-out 0.3s;

    ${t&&Ja.AH`
      transform: rotate(180deg);
    `};
  `},Oi=Ja.AH`
    position: absolute;
    width: 13px;
    height: 3px;
    top: 14px;
    left: 9px;
    background-color: ${tr.Uv};
    transition: all ease-in-out 0.3s;
  `,Gi=e=>{let{isActive:t}=e;return Ja.AH`
    position: absolute;
    width: 3px;
    height: 13px;
    top: 9px;
    left: 14px;
    background-color: ${tr.Uv};
    transition: all ease-in-out 0.3s;

    ${t&&Ja.AH`
      transform: rotate(-90deg);
    `};
  `};const Wi=Ja.Ay.div`${Li}`,Ui=Ja.Ay.div`${Oi}`,qi=Ja.Ay.div`${Gi}`;var Vi=e=>{let{isActive:t,onClick:n}=e;return r.createElement(Wi,{isActive:t,onClick:n},r.createElement(Ui,{isActive:t}),r.createElement(qi,{isActive:t}))};const Qi=Ja.Ay.div`${Ri}`,Xi=(0,Ja.Ay)(te.A).attrs({className:"cbx-bold"})`${Ti}`,Ki=Ja.Ay.div`${Bi}`,Yi=(0,Ja.Ay)(te.A)`${Pi}`;var Ji=function(e){function t(t){var n;return(n=e.call(this,t)||this).toggleAction=n.toggleAction.bind(n),n.state={isQuestionOpen:t.open},n}(0,s.A)(t,e);var n=t.prototype;return n.toggleAction=function(){this.setState((e=>{let{isQuestionOpen:t}=e;return{isQuestionOpen:!t}}))},n.render=function(){const{state:{isQuestionOpen:e},props:{question:t,answer:n}}=this;return(0,T.t2)(t)&&(0,T.t2)(n)?r.createElement(r.Fragment,null,r.createElement(Qi,{onClick:this.toggleAction},r.createElement(Xi,{content:t}),r.createElement(Vi,{isActive:e})),r.createElement(Ki,{isActive:e},r.createElement(Yi,{isActive:e,content:n}))):null},t}(r.PureComponent),Zi=(Ja.AH`
  padding-bottom: 45px;

    .searchHighlight {
      position: relative;

      &:after {
        content: '';
        position: absolute;
        width: calc(100% + 8px);
        height: 100%;
        top: 0;
        left: -6px;
        background-color: ${tr.oA};
        z-index: -1;
        border-radius: 2px;
      }
    }
  `,Ja.AH`
    display: flex;
    flex: 1;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    margin-top: 64px;
  `,Ja.AH`
    display: flex;
    flex-direction: row;
    align-items: center;
    border-bottom: 1px solid ${tr.mR};
  `,Ja.AH`
    min-width: 300px;
    width: 100%;
    max-width: 400px;
    border: 0;
    outline: 0;
    color: ${tr.Qt};
    font-size: ${(0,er.D0)("20px")};

    &::placeholder {
      color: ${tr.Fp};
    }
  `,Ja.AH`
    width: 12px;
    height: 12px;
  `,Ja.AH`
    display: flex;
    border-bottom: 1px solid ${tr.mR};
    justify-content: space-between;
    cursor: pointer;
  `),eo=e=>{let{hasIcon:t}=e;return Ja.AH`
    display: flex;
    align-items: baseline;
    font-size: ${(0,er.D0)("24px")};
    color: ${tr.Qt};
    padding: 44px 0 22px;

    ${er.$_.sm`
      font-size: ${(0,er.D0)("30px")};
      ${t&&Ja.AH`
        padding: 64px 0 42px;
      `}
    `}
  `},to=Ja.AH`
    width: auto;
    height: 38px;
    margin-right: 8px;

    ${er.$_.sm`
      height: max-content;
      margin-right: 16px;
    `}
  `,no=e=>Ja.AH`
    display: block;
    overflow: hidden;
    transition: all 0.3s ease-out;
    will-change: auto;
    max-height: 0;

    ${e.isActive&&Ja.AH`
      will-change: max-height;
      transition: max-height 0.3s ease-in-out;
      max-height: 100%;
    `};
  `;Ja.AH`
    display: flex;
    flex: 1;
    color: black;
    background-color: ${tr.oA};
    margin-top: 44px;
    justify-content: center;
    padding: 24px 16px;
    font-size: ${(0,er.D0)("16px")};
    border-radius: 5px;

    ${er.$_.sm`
      margin-top: 64px;
      font-size: ${(0,er.D0)("20px")};
    `}
  `,Ja.AH`
    display: block;
    font-size: ${(0,er.D0)("14px")};
    color: ${tr.NG};
    text-decoration: underline;
    padding-top: 24px;

    &:hover {
      color: ${tr.NG};
      text-decoration: underline;
      opacity: 0.8;
    }
  `;const ao=(0,Ja.Ay)(Za.A).attrs({bold:!0})`${eo}`,ro=Ja.Ay.img`${to};`,io=Ja.Ay.div`${Zi}`,oo=Ja.Ay.div`${no}`;var lo=function(e){function t(t){var n;return(n=e.call(this,t)||this).toggleAction=n.toggleAction.bind(n),n.state={isCategoryOpen:t.open},n}(0,s.A)(t,e);var n=t.prototype;return n.toggleAction=function(){this.setState((e=>{let{isCategoryOpen:t}=e;return{isCategoryOpen:!t}}))},n.render=function(){const{props:{key:e,category:t,questions:n,open:a,icon:i},state:{isCategoryOpen:o}}=this;return r.createElement(r.Fragment,{key:e},(0,T.t2)(t)&&r.createElement(io,{onClick:this.toggleAction},r.createElement(ao,{hasIcon:(0,T.t2)(i)},(0,T.t2)(i)&&r.createElement(ro,{src:i,onClick:this.handleClick}),t),r.createElement(Vi,{isActive:o})),r.createElement(oo,{isActive:o},o&&(0,T.OP)(n)&&n.map((e=>r.createElement(Ji,{key:(0,T.i7)(e,"key"),question:(0,T.i7)(e,"question"),answer:(0,T.i7)(e,"answer"),open:!1})))))},t}(r.PureComponent),so={wrapper:Ja.AH`
  padding-bottom: 48px;

    .searchHighlight {
      position: relative;

      &:after {
        content: '';
        position: absolute;
        width: calc(100% + 8px);
        height: 100%;
        top: 0;
        left: -6px;
        background-color: ${tr.oA};
        z-index: -1;
        border-radius: 2px;
      }
    }
  `,searchWrapper:Ja.AH`
    display: flex;
    flex: 1;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background-color: ${tr.mR};
    width: 100%;
    margin: 0 auto;
    max-width:800px;
    min-width: 300px;
    padding-bottom: 20px;
    margin-bottom:16px;
    margin-top: 64px;
  `,searchInputWrapper:Ja.AH`
    display: flex;
    flex-direction: row;
    align-items: center;
    border-bottom: 1px solid ${tr.Uv};
  `,searchInput:Ja.AH`
    min-width: 300px;
    width: 100%;
    max-width: 400px;
    border: 0;
    outline: 0;
    color: ${tr.Qt};
    font-size: ${(0,er.D0)("20px")};
    background-color: ${tr.mR};
    &::placeholder {
      color: ${tr.Fp};
    }
  `,searchIcon:Ja.AH`
    width: 12px;
    height: 12px;
  `,searchText:Ja.AH`
    display: flex;
    align-items: baseline;
    font-size: ${(0,er.D0)("20px")};
    color: ${tr.Qt};
    padding: 44px 0 22px;
    ${er.$_.sm`
      font-size: ${(0,er.D0)("30px")};
    `}
  `,categoryWrapper:Ja.AH`
    display: flex;
    border-bottom: 1px solid ${tr.mR};
    justify-content: space-between;
    cursor: pointer;
  `,categoryTitle:e=>{let{hasIcon:t}=e;return Ja.AH`
    display: flex;
    align-items: baseline;
    font-size: ${(0,er.D0)("24px")};
    color: ${tr.Qt};
    padding: 44px 0 22px;

    ${er.$_.sm`
      font-size: ${(0,er.D0)("30px")};
      ${t&&Ja.AH`
        padding: 64px 0 42px;
      `}
    `}
  `},categoryIcon:Ja.AH`
    width: auto;
    height: 38px;
    margin-right: 8px;

    ${er.$_.sm`
      height: max-content;
      margin-right: 16px;
    `}
  `,collapseTitle:Ja.AH`
    display: flex;
    align-items: baseline;
    font-size: ${(0,er.D0)("24px")};
    color: ${tr.Qt};
    padding: 44px 0 22px;

    ${er.$_.sm`
      font-size: ${(0,er.D0)("30px")};
    `}
  `,collapseWrapper:Ja.AH`
    display: flex;
    align-items: baseline;
    gap: 25px;
    cursor: pointer;
  `,noResults:Ja.AH`
    display: flex;
    flex: 1;
    color: black;
    background-color: ${tr.oA};
    margin-top: 44px;
    justify-content: center;
    padding: 24px 16px;
    font-size: ${(0,er.D0)("16px")};
    border-radius: 5px;

    ${er.$_.sm`
      margin-top: 64px;
      font-size: ${(0,er.D0)("20px")};
    `}
  `,seeMoreQuestions:Ja.AH`
    display: block;
    font-size: ${(0,er.D0)("14px")};
    color: ${tr.NG};
    text-decoration: underline;
    padding-top: 24px;

    &:hover {
      color: ${tr.NG};
      text-decoration: underline;
      opacity: 0.8;
    }
  `};const co=Ja.Ay.div`${so.wrapper}`,mo=Ja.Ay.div`${so.searchWrapper}`,uo=Ja.Ay.input.attrs({className:"cbx-bold"})`${so.searchInput}`,po=Ja.Ay.div`${so.searchInputWrapper}`,go=Ja.Ay.img.attrs({src:ji.A})`${so.searchIcon}`,ho=(0,Ja.Ay)(Za.A).attrs({bold:!0})`${so.searchText}`,xo=(0,Ja.Ay)(Za.A).attrs({bold:!0})`${so.categoryTitle}`,fo=Ja.Ay.img`${so.categoryIcon};`,vo=(0,Ja.Ay)(Za.A).attrs({bold:!0})`${so.colapseTitle}`,Ao=Ja.Ay.div`${so.collapseWrapper}`,yo=Ja.Ay.div.attrs({className:"cbx-bold"})`${so.noResults}`,bo=(0,Ja.Ay)(Ni.A).attrs({className:"cbx-bold"})`${so.seeMoreQuestions}`;let Eo=function(e){function t(t){var n,a;return(a=e.call(this,t)||this).getQuestions=e=>e.map(((e,t)=>{const{key:n,category:a,questions:i,open:o,icon:l}=e;return r.createElement(r.Fragment,{key:n||`question${t}`},(0,T.t2)(a)&&r.createElement(xo,{hasIcon:(0,T.t2)(l)},(0,T.t2)(l)&&r.createElement(fo,{src:l}),a),(0,T.OP)(i)&&i.map((e=>r.createElement(Ji,{key:(0,T.i7)(e,"key"),question:(0,T.i7)(e,"question"),answer:(0,T.i7)(e,"answer"),open:o}))))})),a.getCategories=e=>e.map(((t,n)=>{const{key:i,category:o,questions:l,open:s,icon:c}=t,{state:{isCategoryOpen:m}}=a;return r.createElement(r.Fragment,{key:i||`question${n}`},r.createElement(lo,{key:i,category:1===e.length&&a.props.title&&a.props.subtitle?"":o,questions:l,open:m,icon:c}))})),a.onSearch=a.onSearch.bind(a),a.expandAction=a.expandAction.bind(a),a.collapseAction=a.collapseAction.bind(a),a.state={isSearchActive:[],isCategoryOpen:null!==(n=t.open)&&void 0!==n?n:1===t.categoryQuestions.length&&!!t.title&&!!t.subtitle,updatedComponent:!0},a}(0,s.A)(t,e),t.hightlightString=function(e,t){const n={a:"á",e:"é",i:"í",o:"ó",u:"ú",n:"ñ"},a=Object.keys(n).map((e=>e)).join("|"),r=e.map((e=>e.replace(new RegExp(a,"gi"),(e=>`[${e}${n[e]}]`)))).join("|"),i=new RegExp(`([^&]|^)(${r})(?![^<>]*>|[^&]*;)`,"gi");return t.replace(i,'$1<span class="searchHighlight">$2</span>')};var n=t.prototype;return n.onSearch=function(e){const t=e.target.value,n=t&&t.replace(/[^0-9a-zA-Záéíóúñ]/gi," "),{isSearchActive:a}=this.state,r=n?n.split(" ").filter((e=>(0,T.t2)(e))):[];(0,T.OP)(a)&&(0,T.OP)(r)&&r.every((e=>a.includes(e)))||this.setState({isSearchActive:r}),n.length<=0&&this.setState({isSearchActive:null})},n.getSearch=function(){const{hasSearch:e,searchPlaceHolder:t,translations:n}=this.props;return(0,T.t2)(e)?r.createElement(mo,null,r.createElement(ho,null,n.whatCanWeHelpYouFind),r.createElement(po,null,r.createElement(uo,{placeholder:n.search,type:"search",autoComplete:"off",onChange:this.onSearch}),r.createElement(go,null))):null},n.getResults=function(){const{categoryQuestions:e,noResults:t}=this.props,{isSearchActive:n}=this.state,a=JSON.parse(JSON.stringify(e)),i=(e,t)=>e.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").includes(t.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase()),o=a.map((e=>{const t=e.questions.filter((e=>{const t=n.map((t=>i(e.question,t))).some((e=>e)),a=n.map((t=>i(e.answer,t))).some((e=>e));return t&&Object.assign(e,{question:this.constructor.hightlightString(n,e.question)}),a&&Object.assign(e,{answer:this.constructor.hightlightString(n,e.answer)}),t||a}));if((0,T.OP)(t)){const{key:n,category:a,icon:r}=e;return this.getQuestions([{key:n,category:a,icon:r,questions:t,open:!0}])}return null})).filter((e=>(0,T.t2)(e)));return(0,T.OP)(o)?o:r.createElement(yo,null,t)},n.expandAction=function(){this.setState((e=>{let{updatedComponent:t}=e;return{isCategoryOpen:!0,updatedComponent:!t}}))},n.collapseAction=function(){this.setState((e=>{let{updatedComponent:t}=e;return{isCategoryOpen:!1,updatedComponent:!t}}))},n.renderCategories=function(){var e,t;const{props:{categoryQuestions:n,translations:a},state:{updatedComponent:i}}=this;return r.createElement(co,{style:{marginTop:48,paddingLeft:8,paddingRight:8}},!(this.props.title||this.props.subtitle||this.props.description)&&r.createElement(Ao,null,r.createElement(co,{onClick:this.expandAction},r.createElement(vo,null,"+ "+a.expand)),r.createElement(co,{onClick:this.collapseAction},r.createElement(vo,null,"- "+a.collapse))),this.props.title?r.createElement("h2",{style:{color:null!==(e=this.props.titleColor)&&void 0!==e?e:"#EF60A3",fontFamily:"Gotham-Medium",fontSize:16,marginBottom:12,textAlign:"center"}},this.props.title):null,this.props.subtitle?r.createElement("h3",{style:{color:null!==(t=this.props.subtitleColor)&&void 0!==t?t:"#3F2A55",fontFamily:"Gotham-Medium",fontSize:32,marginBottom:48,textAlign:"center"}},this.props.subtitle):null,this.props.description?r.createElement(N.A,{fontSize:{xs:16,md:20},textAlign:"center",mt:4,mb:{xs:4,md:8},sx:{"& p":{mb:0}}},r.createElement(re,{component:"span",innerHtml:this.props.description})):null,i&&this.getCategories(n),!i&&this.getCategories(n))},n.getAllQuestions=function(){const{props:{categoryQuestions:e,translations:t}}=this,n=e.map((e=>e.questions));return Array.prototype.concat.apply([],n)},n.getFAQSchema=function(){const e={"@context":"https://schema.org","@type":"FAQPage",mainEntity:this.getAllQuestions().map((e=>({"@type":"Question",name:e.question,acceptedAnswer:{"@type":"Answer",text:e.answer}})))};return JSON.stringify(e)},n.render=function(){const{props:{categoryQuestions:e,hasSearch:t,seeMoreQuestions:n,seeMoreQuestionsLink:a},state:{isSearchActive:o}}=this;return r.createElement("div",{className:"container"},r.createElement(i.A,null,r.createElement("script",{type:"application/ld+json"},this.getFAQSchema())),r.createElement("div",{className:"row"},r.createElement(co,{className:"col-12"},this.getSearch(),!(0,T.OP)(o)&&this.renderCategories(),(0,T.OP)(o)&&this.getResults(),!(0,T.t2)(t)&&(0,T.t2)(n)&&r.createElement(bo,{href:`${String(null!=a?a:"").startsWith("/")?"":"/"}${a}`},n))))},t}(r.PureComponent);var wo=Eo,$o=n(53982);function _o(e,t){return(0,T.OP)(e)?e.map((e=>({key:(0,T.i7)(e,"key"),question:(0,T.i7)(e,`question_${t}`),answer:(0,T.i7)(e,`answer_${t}`)}))):null}const ko=function(e,t){const n=(0,T.i7)(e,"categoryquestions"),a=(0,T.i7)(e,`searchPlaceHolder_${t}`),r=(0,T.i7)(e,`seeMoreQuestions_${t}`),i=(0,T.i7)(e,"seeMoreQuestionsLink");return{type:"faq",translations:$o.A[t],key:(0,T.i7)(e,"key"),title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],description:null==e?void 0:e[`description_${t}`],titleColor:null==e?void 0:e.title_color,subtitleColor:null==e?void 0:e.subtitle_color,searchPlaceHolder:(0,T.t2)(a)?a:null,hasSearch:(0,T.i7)(e,"hasSearch"),seeMoreQuestions:(0,T.t2)(r)?r:null,seeMoreQuestionsLink:(0,T.t2)(i)?`${t}${i}`:null,categoryQuestions:(0,T.OP)(n)&&n.map((e=>({key:(0,T.i7)(e,"key"),category:(0,T.i7)(e,`category_${t}`),icon:(0,T.t2)((0,T.i7)(e,"icon.url"))?(0,T.i7)(e,"icon.url"):null,questions:_o((0,T.i7)(e,"questions"),t)})))}};var Co=function(e){function t(){var t;return(t=e.call(this)||this).state={loaded:!1,faqData:!1},t}(0,s.A)(t,e);var n=t.prototype;return n.componentDidMount=function(){Rt.A.get(`https://content.crossborderxpress.com/faqs?id=${this.props.faqId}`).then((e=>{e.data&&Array.isArray(e.data)&&e.data.length>0?this.setState({faqData:ko(e.data[0],this.props.locale),loaded:!0}):this.setState({loaded:!0})}))},n.render=function(){const{loaded:e,faqData:t}=this.state;return e&&t?r.createElement(wo,t):r.createElement(r.Fragment,null)},t}(r.Component);const So=function(e,t){let n=(0,T.i7)(e,"items");return n||(n=(0,T.i7)(e,"featuredpages")),{locale:t,items:(0,T.OP)(n)&&n.map((e=>({key:(0,T.i7)(e,"id"),title:(0,T.i7)(e,`title_${t}`),slug:(0,T.i7)(e,`url_${t}`),image:(0,T.i7)(e,"thumbnail.url")})))}};var Fo=n(46690);var zo=Ja.AH`
    z-index: 5;
    position: absolute;
    bottom: 32px;
    right: 32px;
    width: 16px;
    height:16px;
    max-width:16px;
  `,Io=Ja.AH`
    color: ${tr.Qt};
    font-size: ${(0,er.D0)("16px")};
    line-height: ${(0,er.D0)("20px")};
    margin-bottom: 20px;
    position: relative;
    z-index: 5;
  `,Mo=Ja.AH`
    color: #3F2B56;
    font-size: ${(0,er.D0)("20px")};
    line-height: ${(0,er.D0)("24px")};
    position: relative;
    z-index: 5;
    text-align:center;
    width:100%;
  `,Ho=Ja.AH`
    position: relative;
    overflow: hidden;
    width: 90%;
    border-radius:18px;
    box-shadow: 0px 0px 3px 3px rgba(125, 125, 125, .40);
    background-color: ${tr.UE};
    margin: 36px auto;
    padding: 0;
    ${er.$_.sm`
      border-radius: 18px;
      background-size: cover;
    `};
    background-color: #F9AA23;
  `,Do=Ja.AH`
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    justify-content: flex-start;
    background-color: rgb(230,230,230);
    height: 100px;
    padding: 1em 2em;
  `,jo=Ja.AH`
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-start;
    height: 250px;
    width:100%;
    background-color: white;
    fit-content: cover;
    object-fit: cover;
  `;const No=(0,Ja.Ay)(Za.A)`
  ${Mo};
`,Ro=Ja.Ay.div`
  ${Ho};
`,To=Ja.Ay.div`
  ${Do};
`,Bo=Ja.Ay.div`
  ${jo};
`,Po=((0,Ja.Ay)(Za.A)`
  ${Io};
`,Ja.Ay.a`
  ${zo};
`,Ja.Ay.a``),Lo=e=>{let{title:t,slug:n,className:a,image:i,gradientColor:o,alt:l}=e;return r.createElement(Ro,{className:a,gradientColor:o},r.createElement(Po,{href:n},r.createElement(Bo,null,r.createElement(R.A,{fluid:i,imgStyle:{},alt:l})),r.createElement(To,null,r.createElement(No,{className:"cbx-bold",tag:"h3"},t))))};Lo.defaultProps={backgroundAlignment:"center"};var Oo=Lo,Go=Ja.AH`
    transform: translateY(-24px);
    ${er.$_.md`
      margin-top: -162px;
    `};
  `,Wo=Ja.AH`
    ${er.$_.sm`
      min-height: 350px;
    `};

    ${er.$_.md`
      min-height:350px;
    `};
  `,Uo=Ja.AH`
    padding: 0;

    ${er.$_.sm`
      padding-left: 8px;
      padding-right: 8px;
    `};
  `;const qo=["green","pink","yellow","purple","aqua"],Vo=Ja.Ay.div`
  ${Go};
`,Qo=Ja.Ay.div`${Uo}`,Xo=(0,Ja.Ay)(Oo)`${Wo}`;var Ko=e=>{let{items:t}=e;return r.createElement(Vo,{style:{backgroundColor:"white"}},r.createElement("div",{className:"container"},r.createElement("div",{className:"row",style:{}},t.map(((e,t)=>r.createElement(Qo,{className:"col-12 col-sm-4",key:e.title},r.createElement(Xo,Object.assign({className:"col"},e,{gradientColor:qo[t%5]}))))))))};var Yo=function(e){function t(){var t;return(t=e.call(this)||this).state={loaded:!1,featuredBlog:!1},t}(0,s.A)(t,e);var n=t.prototype;return n.componentDidMount=function(){Rt.A.get(`https://content.crossborderxpress.com/featuredblogs?id=${this.props.featureblogId}`).then((e=>{e.data&&Array.isArray(e.data)&&e.data.length>0?this.setState({featuredBlog:So(e.data[0],this.props.locale),loaded:!0}):this.setState({loaded:!0})}))},n.render=function(){const{loaded:e,featuredBlog:t}=this.state;return e&&t?r.createElement(Ko,t):r.createElement(r.Fragment,null)},t}(r.Component),Jo=Ja.AH`
    width: 100%;
    min-height: 368px;
    position: relative;
    z-index: 5;
    margin-bottom: 30px;
  `,Zo=Ja.AH`
    color: ${tr.UE};
    position: relative;
    z-index: 5;
    padding: 15px;

    ${er.$_.sm`
      width: 250px;
      margin-left: 80px;
    `}
  `,el=Ja.AH`
    font-size: ${(0,er.D0)("14px")};
    position: relative;
    z-index: 5;

    a {
      color: ${tr.NG};
      font-family: 'Open Sans Bold', sans-serif;
      font-weight: 700;
    }
  `,tl=Ja.AH`
    margin-bottom: 15px;
    font-size: ${(0,er.D0)("19px")};
    position: relative;
    z-index: 5;
  `,nl=Ja.AH`
    width: 100%;
    height: 100%;
    position: absolute;
    left: 0;
    top: 0;
    background: linear-gradient(${tr.N8});

    ${er.$_.sm`
      width: 544px;
    `}
  `;const al=Ja.Ay.div`
  ${Jo}
`,rl=Ja.Ay.div`
  ${Zo}
`,il=Ja.Ay.div`
  ${el}
`,ol=(0,Ja.Ay)(Za.A)`
  ${tl}
`,ll=Ja.Ay.div`
  ${nl}
`;var sl=e=>{let{title:t,content:n,image:a,className:i,alt:o}=e;return r.createElement("div",{className:"container"},r.createElement("div",{className:"row"},r.createElement("div",{className:"col-12"},r.createElement(al,{className:i},r.createElement(rl,null,r.createElement(ol,{tag:"h2",bold:!0},t),r.createElement(il,{dangerouslySetInnerHTML:{__html:n}})),r.createElement(ll,null),r.createElement(Fo.A,null,r.createElement(R.A,{fluid:a,alt:o}))))))},cl=n(43806);var ml=function(e){function t(){var t;return(t=e.call(this)||this).state={loaded:!1,rawHtmlData:!1},t}(0,s.A)(t,e);var n=t.prototype;return n.componentDidMount=function(){Rt.A.get(`https://content.crossborderxpress.com/rawhtmls?id=${this.props.rawHtmlId}`).then((e=>{var t,n,a;e.data&&Array.isArray(e.data)&&e.data.length>0?this.setState({rawHtmlData:(t=e.data[0],n=this.props.locale,{page_uri:a,key:(0,T.i7)(t,"key"),content:(0,T.i7)(t,`content_${n}`)}),loaded:!0}):this.setState({loaded:!0})}))},n.render=function(){const{loaded:e,rawHtmlData:t}=this.state;return e&&t?r.createElement(te.A,Object.assign({locale:this.props.locale,pageUri:this.props.pageUri},t)):r.createElement(r.Fragment,null)},t}(r.Component),dl=e=>{let{icon:t,theme:n}=e;return Ja.AH`
    display: flex;
    flex-direction: column;
    overflow: hidden;
    background-image: url(${t});
    background-repeat: no-repeat;
    background-size: ${n.isWhite?"55%":"contain"};
    background-position: 95% 0px;
    padding: 15px 15px;
    margin: 30px 0px;
    width: 100%;
    border-radius: 12px;
    ${er.$_.sm`
      background-position: right;
      padding:0px 1.5vw;
      width: 100%;
    `};

    ${er.$_.md`
      padding:0px 15px;
      width: 100%;
    `};
  `},ul=e=>{let{theme:t}=e;return Ja.AH`
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 16px 16px 16px 16px;
    height: 100%;
    width: 90%;
    margin: 16px auto;
    border-radius: 12px;
    ${t.border&&Ja.AH`box-shadow: 0px 0px 2px 2px rgba(125, 125, 125, .5);`}
    ${er.$_.sm`
      width:'100%';
    `}

  `},pl=Ja.AH`
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-start;
    max-height: 200px;
    width:100%;
    fit-content: cover;
    object-fit: cover;
  `,gl=e=>{let{theme:t}=e;return Ja.AH`
    display: flex;
    color: ${(0,T.i7)(t,"secondary",tr.NG)};
    font-size: ${(0,er.D0)("14px")};
    line-height: ${(0,er.D0)("21px")};
    margin-top:auto;
    width:80%;
    text-align:center;
    justify-content:center;
    align-items: center;
    flex: 1;
    flex-grow:0;

    ${t.button&&Ja.AH`
      background-color: ${(0,T.i7)(t,"primary",tr.NG)};
      color: white;
      padding: 0.25em 1em;
      border-radius: 6px;
    `}

    &:hover {
      background-color: ${(0,T.i7)(t,"hover",tr.NG)};
      color: white;
      text-decoration: none;
    }
  `},hl=e=>{let{theme:t}=e;return Ja.AH`
    color: '#2D2F31';
    font-family: 'Gotham-Light',
    font-size: ${(0,er.D0)("16px")};
    line-height: ${(0,er.D0)("20px")};
    margin-top: 20px;
    text-align: center;
  `},xl=e=>{let{theme:t}=e;return Ja.AH`
    color: ${(0,T.i7)(t,"primary","white")};
    font-size: ${(0,er.D0)("26px")};
    line-height: ${(0,er.D0)("35px")};
    margin-bottom: 20px;

    ${er.$_.sm`
       font-size:2.4vw;
       line-height:130%;
    `};

    ${er.$_.md`
       font-size: ${(0,er.D0)("24px")};
       line-height: ${(0,er.D0)("37px")};
    `};
  `};const fl=(0,Ja.Ay)(Za.A)`
  ${xl};
`,vl=(0,Ja.Ay)(Za.A)`
  ${hl};
`,Al=Ja.Ay.a`
  ${gl};
`,yl=Ja.Ay.div`
  ${dl};
`,bl=Ja.Ay.div`
  ${pl};
`,El=Ja.Ay.div`
  ${ul};
`;var wl=e=>{let{title:t,description:n,callToAction:a,link:i,className:o,icon:l}=e;return r.createElement(yl,{className:o,style:{textAlign:"center",alignItems:"center"}},r.createElement(El,null,r.createElement(bl,{style:{width:"100px",height:"120px",display:"flex",alignItems:"center",justifyContent:"center"}},r.createElement("img",{src:l,style:{height:"120px"},alt:a})),r.createElement(fl,{className:"cbx-bold",tag:"h3"},t),r.createElement(vl,{tag:"p"},n),a&&r.createElement(Al,{href:i,alt:a},a)))},$l=(Ja.AH`
    ${er.$_.sm`
       padding: 4.5vw 0px 6vw 0px;
    `};
    ${er.$_.md`
      padding: 45px 0px 60px 0px;
    `};
  `,e=>{let{isPurple:t}=e;return Ja.AH`
    ${er.$_.sm`
       padding: 2vw 0px 2vw 0px;
    `};
    ${er.$_.md`
      padding: 5px 0px 5px 0px;
    `};

    ${t&&Ja.AH`
      background-color: #F3F2F5;
      ${er.$_.sm`
          padding: 2vw 0px;
      `};
      ${er.$_.md`
        padding: 0px 0px;
      `};
    `}

  `});const _l=Ja.Ay.div`
  ${$l};
`,kl={primary:tr.NG,secondary:tr.Qt,border:!0,isWhite:!0,button:!0},Cl={primary:tr.Jt,secondary:tr.Qt,border:!1,isWhite:!1,button:!1};var Sl=e=>{let{items:t,isPurple:n}=e;return r.createElement(Ja.NP,{theme:n?Cl:kl},r.createElement(_l,{isPurple:n},r.createElement("div",{className:"container"},r.createElement("div",{className:"row",style:{alignItems:"flex-start"}},t.map((e=>r.createElement(wl,Object.assign({key:e.title,className:"col-12 col-sm-4"},e))))))))};const Fl=function(e,t){const n=(0,T.i7)(e,"featureitems");return{widgetType:"step",key:(0,T.i7)(e,"key"),isPurple:(0,T.i7)(e,"isPurple"),items:(0,T.OP)(n)&&n.map((e=>({key:(0,T.i7)(e,"id"),title:(0,T.i7)(e,`title_${t}`),description:(0,T.i7)(e,`description_${t}`),callToAction:(0,T.i7)(e,`callToAction_${t}`),icon:(0,T.i7)(e,"icon.image.url"),link:(0,T.TE)((0,T.i7)(e,"link"),t)})))}};var zl=function(e){function t(){var t;return(t=e.call(this)||this).state={loaded:!1,featuredBlog:!1},t}(0,s.A)(t,e);var n=t.prototype;return n.componentDidMount=function(){Rt.A.get(`https://content.crossborderxpress.com/steps?id=${this.props.stepId}`).then((e=>{e.data&&Array.isArray(e.data)&&e.data.length>0?this.setState({loadedStep:Fl(e.data[0],this.props.locale),loaded:!0}):this.setState({loaded:!0})}))},n.render=function(){const{loaded:e,loadedStep:t}=this.state;return e&&t?r.createElement(Sl,t):r.createElement(r.Fragment,null)},t}(r.Component);const Il=e=>{let{children:t}=e;const{0:n,1:a}=(0,r.useState)(null);return r.createElement(Dt.Provider,{value:{activeTag:n,setActiveTag:a}},t)};function Ml(e,t,n,a){switch(e){case"articlelp":return((e,t)=>{var n,a;return{key:null==e?void 0:e.key,label:e.label,variant:null==e?void 0:e.variant,children:null==e?void 0:e[`children_${t}`],direction:null==e?void 0:e.direction,title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],description:null==e?void 0:e[`description_${t}`],images:null!==(n=null==e||null===(a=e.images)||void 0===a?void 0:a.map((e=>{var t,n;return null==e||null===(t=e.large)||void 0===t||null===(n=t.childImageSharp)||void 0===n?void 0:n.fluid})))&&void 0!==n?n:[],disclaimer:null==e?void 0:e[`disclaimer_${t}`],cta:{position:null==e?void 0:e.ctaPosition,text:null==e?void 0:e[`ctaText_${t}`],url:null==e?void 0:e[`ctaUrl_${t}`]},backgroundColor:null==e?void 0:e.backgroundColor,contentAlignment:null==e?void 0:e.contentAlignment,containerId:null==e?void 0:e.containerId}})(t,n);case"appBanner":return((e,t)=>{let n="_en";return"es"===t&&(n="_es"),console.log(e),{image:(0,T.i7)(e,`image${n}.childImageSharp.fluid`)}})(t,n);case"commentcarousel":return((e,t)=>{var n,a;return{key:null==e?void 0:e.key,variant:null==e?void 0:e.variant,title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],comments:null!==(n=null==e||null===(a=e.comments)||void 0===a?void 0:a.map((e=>{var n,a,r,i;return{body:null!==(n=null==e?void 0:e[`body_${t}`])&&void 0!==n?n:"",rating:null!==(a=null==e?void 0:e.rating)&&void 0!==a?a:0,user:{firstName:null==e?void 0:e.userFirstName,lastName:null==e?void 0:e.userLastName,avatar:null==e||null===(r=e.userAvatar)||void 0===r||null===(i=r.childImageSharp)||void 0===i?void 0:i.fluid,city:null==e?void 0:e.userCity}}})))&&void 0!==n?n:[]}})(t,n);case"hero":return function(e,t){return{widgetType:"hero",key:(0,T.i7)(e,"key"),label:null==e?void 0:e.label,title:(0,T.i7)(e,`title_${t}`),description:(0,T.i7)(e,`description_${t}`),textCall:(0,T.i7)(e,`textCall_${t}`),urlCall:(0,T.i7)(e,`urlCall_${t}`),ctaId:null==e?void 0:e.cta_id,fluid:(0,T.i7)(e,"image.large.childImageSharp.fluid"),videoUrl:null==e?void 0:e[`video_url_${t}`]}}(t,n);case"secondaryBanner":return((e,t)=>{let n="_en";return"es"===t&&(n="_es"),{title:e["title"+n],description:e["description"+n],layout:e.layout,containerId:null==e?void 0:e.container_id}})(t,n);case"step":return function(e,t){return{locale:t,stepId:(0,T.i7)(e,"key")}}(t,n);case"diagonalbackground":return function(e){return{widgetType:"diagonalBackground",key:(0,T.i7)(e,"key"),height:(0,T.i7)(e,"height"),backgroundColor:(0,T.i7)(e,"backgroundColor")}}(t);case"card":return function(e,t){const n=(0,T.i7)(e,"items");return{widgetType:"card",key:(0,T.i7)(e,"key"),items:(0,T.OP)(n)&&n.map((e=>({key:(0,T.i7)(e,"key"),backgroundImage:(0,T.i7)(e,"backgroundImage.childImageSharp.fluid"),title:(0,T.i7)(e,`title_${t}`),description:(0,T.i7)(e,`description_${t}`),htmlDescription:(0,T.i7)(e,`htmlDescription_${t}`),link:(0,T.TE)((0,T.i7)(e,"link"),t),gradientColor:(0,T.i7)(e,"gradientColor","pink"),backgroundAlignment:(0,T.t2)((0,T.i7)(e,"backgroundAlignment"))?(0,T.i7)(e,"backgroundAlignment"):"center",alt:(0,T.i7)(e,`background_alt_${t}`)})))}}(t,n);case"ticketcard":return((e,t)=>({widgetType:"ticketcard",key:e.key,season:null==e?void 0:e.season,title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],titleColor:e.title_color,subtitleColor:e.subtitle_color,items:e.items.map((e=>({title:e[`title_${t}`],description:e[`content_${t}`],highSeason:e[`high_season_${t}`],regularSeason:e[`std_season_${t}`],children:e[`low_season_${t}`],backgroundIcon:e.backgroundIcon.publicURL,typeColor:e.typeColor,alt:e[`background_alt_${t}`]}))),containerId:e.container_id}))(t,n);case"titledescription":return function(e,t){return{type:"ticketdescription",key:(0,T.i7)(e,"key"),title:(0,T.i7)(e,`title_${t}`),description:(0,T.i7)(e,`description_${t}`)}}(t,n);case"promotion":return((e,t)=>{const n=(0,T.i7)(e,"items"),a=(0,T.i7)(e,"innerLink");return{maxWidth:1e3,displayMex:(0,T.i7)(e,"DisplayMex"),displayGlobal:(0,T.i7)(e,"DisplayGlobal"),title:(0,T.i7)(e,`title_${t}`),subtitle:(0,T.i7)(e,`subtitle_${t}`),aspectRatio:(0,T.i7)(e,"aspectRatio")||void 0,items:(0,T.OP)(n)&&n.map((e=>{const n=(0,T.i7)(e,"descriptionColor"),r=(0,T.i7)(e,"titleColor"),i=(0,T.i7)(e,"termsColor"),o=a?`${t}/${(0,T.i7)(e,"link")}`:(0,T.i7)(e,"link");return{key:(0,T.i7)(e,"key"),title:(0,T.i7)(e,`title_${t}`),description:(0,T.i7)(e,`description_${t}`),callToAction:(0,T.i7)(e,`callToAction_${t}`),descriptionColor:(0,T.t2)(n)?n:void 0,titleColor:(0,T.t2)(r)?r:void 0,termsColor:(0,T.t2)(i)?i:void 0,terms:(0,T.i7)(e,`terms_${t}`),link:o,innerLink:(0,T.i7)(e,"innerLink"),backgroundImage:(0,T.i7)(e,"backgroundImage.publicURL")}}))}})(t,n);case"rawhtml":return function(e,t,n){return{locale:t,pageUri:n,rawHtmlId:(0,T.i7)(e,"key")}}(t,n,a);case"youtubeplayer":return((e,t)=>({title:(0,T.i7)(e,`title_${t}`),subtitle:(0,T.i7)(e,`subtitle_${t}`),children:(0,T.i7)(e,`children_${t}`),embedUrl:(0,T.i7)(e,`embed_url_${t}`)}))(t,n);case"requiredDocumentation":return((e,t)=>({label:e.label,title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],disclaimer:null==e?void 0:e[`disclaimer_${t}`]}))(t,n);case"contentcard":return function(e,t){const n=(0,T.i7)(e,"imageAlignment");return{key:(0,T.i7)(e,"key"),label:null==e?void 0:e.label,contentCardId:(0,T.i7)(e,"key"),title:(0,T.i7)(e,`title_${t}`),video:(0,T.i7)(e,`video_${t}`),videoText:(0,T.i7)(e,`videoText_${t}`),primaryColor:(0,T.i7)(e,"primaryColor"),secondaryColor:(0,T.i7)(e,"secondaryColor"),alignImageRight:(0,T.i7)(e,"alignImageRight"),htmlContent:(0,T.i7)(e,`htmlContent_${t}`),callToAction:(0,T.i7)(e,`callToAction_${t}`),link:(0,T.TE)((0,T.i7)(e,"link"),t),externalEmbed:(0,T.i7)(e,"externalEmbed"),mainImage:(0,T.i7)(e,"mainImage"),imageAlignment:(0,T.t2)(n)?n:"center",alt:(0,T.i7)(e,`image_alt_${t}`),detailsLink:(0,T.i7)(e,"DetailsLink"),detailsText:(0,T.i7)(e,`DetailsText_${t}`),videoUrl:(0,T.i7)(e,`video_url_${t}`)}}(t,n);case"faq":return function(e,t){return{locale:t,faqId:(0,T.i7)(e,"key")}}(t,n);case"imageopening":return function(e,t){return{image:(0,T.i7)(e,"image.childImageSharp.fluid"),title:(0,T.i7)(e,`title_${t}`),content:(0,T.i7)(e,`content_${t}`),alt:(0,T.i7)(e,`image_alt_${t}`)}}(t,n);case"jobscontactform":return function(e,t){return{content:(0,T.i7)(e,`content_${t}`),title:(0,T.i7)(e,`title_${t}`),endPoint:(0,T.i7)(e,"endpoint"),errorLabel:(0,T.i7)(e,`error_${t}`),successLabel:(0,T.i7)(e,`success_${t}`),locale:t}}(t,n);case"chart":return function(e,t){return{locale:t,chartId:(0,T.i7)(e,"key")}}(t,n);case"commentsform":return function(e,t){return{label:null==e?void 0:e.label,title:(0,T.i7)(e,`title_${t}`),instruction:(0,T.i7)(e,`instruction_${t}`),errorLabel:(0,T.i7)(e,`error_${t}`),successLabel:(0,T.i7)(e,`success_${t}`),endPoint:(0,T.i7)(e,"endpoint"),locale:t,containerId:null==e?void 0:e.containerId}}(t,n);case"experience":return function(e,t,n){return{type:"experience",key:(0,T.i7)(e,"key"),title:(0,T.i7)(e,`title_${t}`),subtitle:(0,T.i7)(e,`subtitle_${t}`),locale:t,pageUri:n,groupId:(0,T.i7)(e,"key")}}(t,n,a);case"experiencearticle":return function(e,t){return{type:"experiencearticle",locale:t,key:(0,T.i7)(e,"key"),title:(0,T.i7)(e,`title_${t}`),review:(0,T.i7)(e,`review_${t}`),content:(0,T.i7)(e,`content_${t}`),image:(0,T.i7)(e,"image.childImageSharp.fluid")}}(t,n);case"parking":return function(e,t){return{widgetType:"parking",key:(0,T.i7)(e,"key"),url:(0,T.i7)(e,"url"),locale:t}}(t,n);case"parkingPrice":return((e,t)=>({label:e.label,title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],season:null==e?void 0:e.season,config:null==e?void 0:e[`config_${t}`],containerId:e.container_id}))(t,n);case"featuredblog":return function(e,t){return{locale:t,featureblogId:(0,T.i7)(e,"key")}}(t,n);case"shuttlePrice":case"travelclubPrice":case"wheelsPrice":return{};case"columns":return((e,t)=>{const n=(0,T.i7)(e,"columncards");return{title:(0,T.i7)(e,`title_${t}`),subtitle:(0,T.i7)(e,`subtitle_${t}`),titleColor:null==e?void 0:e.title_color,subtitleColor:null==e?void 0:e.subtitle_color,description:null==e?void 0:e[`description_${t}`],items:(0,T.OP)(n)&&n.map((e=>({key:(0,T.i7)(e,"key"),backgroundImage:(0,T.i7)(e,"backgroundImage.childImageSharp.fluid"),title:(0,T.i7)(e,`title_${t}`),description:(0,T.i7)(e,`description_${t}`)}))),backgroundColor:null==e?void 0:e.backgroundColor,variant:null==e?void 0:e.variant}})(t,n);case"herolp":return((e,t)=>({label:e.label,variant:null==e?void 0:e.variant,title:(0,T.i7)(e,`title_${t}`),description:(0,T.i7)(e,`description_${t}`),textCall:(0,T.i7)(e,`textCall_${t}`),urlCall:(0,T.i7)(e,`urlCall_${t}`),ctaId:null==e?void 0:e.cta_id,ctaVariant:null==e?void 0:e.cta_variant,subtitle:(0,T.i7)(e,`subtitle_${t}`),bottomText:(0,T.i7)(e,`bottomText_${t}`),fluid:(0,T.i7)(e,"image.large.childImageSharp.fluid"),mobileImage:(0,T.i7)(e,"image.small.childImageSharp.fluid"),showMobileImage:null==e?void 0:e.show_mobile_image,imageWidth:null==e?void 0:e.image_width,multimediaContent:null==e?void 0:e.multimediaContent,children:null==e?void 0:e[`children_${t}`],height:null==e?void 0:e.height,linearGradient:null==e?void 0:e.linearGradient,containerId:null==e?void 0:e.container_id,background:null==e?void 0:e.background}))(t,n);case"table":return((e,t)=>{let n="_en";return"es"===t&&(n="_es"),{title:e["title"+n],disclaimer:e["disclaimer"+n],items:null==e?void 0:e[`items_${t}`].map((e=>({title:e.title,description:e.description})))}})(t,n);case"diagram":return((e,t)=>{var n,a,r,i;return{key:null==e?void 0:e.key,title:null!==(n=null==e?void 0:e[`title_${t}`])&&void 0!==n?n:"",items:null!==(a=null==e||null===(r=e.diagramcardsgroups)||void 0===r||null===(i=r.map)||void 0===i?void 0:i.call(r,(e=>{var n;return null===(n=e.diagramcards)||void 0===n?void 0:n.map((e=>{var n,a,r,i;return{backgroundImage:null==e||null===(n=e.backgroundImage)||void 0===n||null===(a=n.childImageSharp)||void 0===a?void 0:a.fluid,description:null!==(r=null==e?void 0:e[`description_${t}`])&&void 0!==r?r:"",disclaimer:null!==(i=null==e?void 0:e[`disclaimer_${t}`])&&void 0!==i?i:""}}))})))&&void 0!==a?a:[]}})(t,n);case"seasonscalendar":return((e,t)=>({label:e.label,title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],children:null==e?void 0:e[`children_${t}`],seasons:null==e?void 0:e.seasons,calendarHeader:null==e?void 0:e[`calendar_header_${t}`]}))(t,n);case"featuretable":return((e,t)=>({label:e.label,variant:null==e?void 0:e.variant,title:null==e?void 0:e[`title_${t}`],subtitle:null==e?void 0:e[`subtitle_${t}`],children:null==e?void 0:e[`children_${t}`],headers:null==e?void 0:e[`headers_${t}`],features:null==e?void 0:e[`features_${t}`],disclaimer:null==e?void 0:e[`disclaimer_${t}`],backgroundColor:null==e?void 0:e.background_color}))(t,n);case"quickaccessbanner":return((e,t)=>{var n;return{label:e.label,children:null==e?void 0:e[`content_${t}`],ctaText:null==e?void 0:e[`cta_text_${t}`],ctaUrl:null==e?void 0:e[`cta_url_${t}`],triggerSelector:(null!==(n=null==e?void 0:e.trigger_selector)&&void 0!==n?n:"").split(",").filter((e=>e))}})(t,n);default:return null}}const Hl=e=>r.createElement(aa.X,null,r.createElement(ha,e));let Dl=function(e){function t(t){var n;n=e.call(this,t)||this;const a=(0,T.i7)(t,"data.widgets.edges"),r=a&&(0,T.OP)(a)&&(0,T.i7)(a[0],"node");let i;return r&&(i=Object.keys(r).filter((e=>(0,T.OP)(r[e]))).reduce(((e,a)=>(Array.from(new Map(r[a].map((e=>[e.key,e]))).values()).forEach((r=>{e.push({component:n.constructor.getWidgetComponent(a),props:Ml(a,r,t.locale,t.page_uri),position:(0,T.i7)(r,"widgetPosition",0)})})),e)),[]).sort(((e,t)=>e.position-t.position))),n.state={widgets:i},n}return(0,s.A)(t,e),t.getWidgetComponent=function(e){switch(e){case"articlelp":return We;case"commentcarousel":return It;case"diagram":return me;case"hero":return ve;case"secondaryBanner":return Re;case"step":return zl;case"diagonalbackground":return ii;case"card":return ae;case"ticketcard":return In.q;case"titledescription":return Be;case"promotion":return cl.D;case"rawhtml":return ml;case"requiredDocumentation":return He;case"contentcard":return Ut;case"faq":return Co;case"imageopening":return sl;case"jobscontactform":return Jr;case"chart":return yr;case"commentsform":return ia.features[ra.contactForm].enabled?Hl:Rr;case"experience":return Di;case"experiencearticle":return Mi;case"parking":default:return null;case"parkingPrice":return Fn;case"featuredblog":return Yo;case"appBanner":return G;case"shuttlePrice":return zn.dZ;case"travelclubPrice":return za;case"wheelsPrice":return Ya;case"columns":return le;case"herolp":return we;case"table":return Te;case"seasonscalendar":return dn;case"featuretable":return Xt;case"quickaccessbanner":return Se;case"youtubeplayer":return Fe}},t.prototype.render=function(){const{state:{widgets:e}}=this;return e?r.createElement(Il,null,e.map(((e,t)=>(0,T.i7)(e,"component")&&r.createElement(e.component,Object.assign({},e.props,{key:`widgetsIndex${t.toString()}`}))))):"no hay widgets"},t}(r.PureComponent);var jl=Dl;var Nl=e=>{const{data:t,pageContext:{currentPage:n}}=e;let{language:s}=(0,a.useI18next)();s||(s="en");const c=(0,T.i7)(e,`pageContext.${s}MetaTitle`);let m=(0,T.i7)(e,`pageContext.${s}MetaDescription`),d=(0,T.i7)(e,`pageContext.${s}MetaKeywords`);return m&&0!==m.length||(m=c),d&&0!==d.length||(d="cbx, crossborder express, tijuana, mexico, usa"),r.createElement(r.Fragment,null,r.createElement(i.A,{title:c,meta:[{name:"description",content:m},{name:"keywords",content:d},{name:"viewport",content:"width=device-width"}]},r.createElement("html",{lang:s})),r.createElement(o.P,e,r.createElement(l.A,null,r.createElement("section",{style:{width:"auto",minHeight:800}},r.createElement(jl,{data:t,locale:s,page_uri:n})))))}},98200:function(e,t){"use strict";t.A="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTMiIGhlaWdodD0iMTMiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CiAgPHBhdGggZD0iTTExLjcgMTAuNWMuMy4zLjYuNi41IDEgMCAuMy0uNC42LS44LjctLjMgMC0uNi0uMi0uOS0uNUw2LjkgOC4yYTQuNCA0LjQgMCAxIDEgMS4zLTEuM2wzLjUgMy42ek00LjUgN2EyLjUgMi41IDAgMSAwIDAtNSAyLjUgMi41IDAgMCAwIDAgNXoiIGZpbGw9IiMzRjJBNTUiIGZpbGwtcnVsZT0iZXZlbm9kZCIvPgo8L3N2Zz4K"}}]);
//# sourceMappingURL=component---src-legacy-templates-page-js-f089e71395504c267b5e.js.map