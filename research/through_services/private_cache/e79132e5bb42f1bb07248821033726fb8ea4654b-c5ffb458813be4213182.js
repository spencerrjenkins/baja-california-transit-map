"use strict";(self.webpackChunkcbx=self.webpackChunkcbx||[]).push([[7989],{64333:function(e,t,a){var i=a(24994);t.A=void 0;var r,n=i(a(12475)),d=i(a(6221)),s=i(a(54893)),o=i(a(94634)),l=i(a(96540)),u=i(a(5556)),c=function(e){var t=(0,o.default)({},e),a=t.resolutions,i=t.sizes,r=t.critical;return a&&(t.fixed=a,delete t.resolutions),i&&(t.fluid=i,delete t.sizes),r&&(t.loading="eager"),t.fluid&&(t.fluid=w([].concat(t.fluid))),t.fixed&&(t.fixed=w([].concat(t.fixed))),t},f=function(e){var t=e.media;return!!t&&(x&&!!window.matchMedia(t).matches)},p=function(e){var t=e.fluid,a=e.fixed,i=g(t||a||[]);return i&&i.src},g=function(e){if(x&&function(e){return!!e&&Array.isArray(e)&&e.some((function(e){return void 0!==e.media}))}(e)){var t=e.findIndex(f);if(-1!==t)return e[t];var a=e.findIndex((function(e){return void 0===e.media}));if(-1!==a)return e[a]}return e[0]},m=Object.create({}),h=function(e){var t=c(e),a=p(t);return m[a]||!1},b="undefined"!=typeof HTMLImageElement&&"loading"in HTMLImageElement.prototype,x="undefined"!=typeof window,y=x&&window.IntersectionObserver,v=new WeakMap;function S(e){return e.map((function(e){var t=e.src,a=e.srcSet,i=e.srcSetWebp,r=e.media,n=e.sizes;return l.default.createElement(l.default.Fragment,{key:t},i&&l.default.createElement("source",{type:"image/webp",media:r,srcSet:i,sizes:n}),a&&l.default.createElement("source",{media:r,srcSet:a,sizes:n}))}))}function w(e){var t=[],a=[];return e.forEach((function(e){return(e.media?t:a).push(e)})),[].concat(t,a)}function E(e){return e.map((function(e){var t=e.src,a=e.media,i=e.tracedSVG;return l.default.createElement("source",{key:t,media:a,srcSet:i})}))}function L(e){return e.map((function(e){var t=e.src,a=e.media,i=e.base64;return l.default.createElement("source",{key:t,media:a,srcSet:i})}))}function $(e,t){var a=e.srcSet,i=e.srcSetWebp,r=e.media,n=e.sizes;return"<source "+(t?"type='image/webp' ":"")+(r?'media="'+r+'" ':"")+'srcset="'+(t?i:a)+'" '+(n?'sizes="'+n+'" ':"")+"/>"}var R=function(e,t){var a=(void 0===r&&"undefined"!=typeof window&&window.IntersectionObserver&&(r=new window.IntersectionObserver((function(e){e.forEach((function(e){if(v.has(e.target)){var t=v.get(e.target);(e.isIntersecting||e.intersectionRatio>0)&&(r.unobserve(e.target),v.delete(e.target),t())}}))}),{rootMargin:"200px"})),r);return a&&(a.observe(e),v.set(e,t)),function(){a.unobserve(e),v.delete(e)}},z=function(e){var t=e.src?'src="'+e.src+'" ':'src="" ',a=e.sizes?'sizes="'+e.sizes+'" ':"",i=e.srcSet?'srcset="'+e.srcSet+'" ':"",r=e.title?'title="'+e.title+'" ':"",n=e.alt?'alt="'+e.alt+'" ':'alt="" ',d=e.width?'width="'+e.width+'" ':"",s=e.height?'height="'+e.height+'" ':"",o=e.crossOrigin?'crossorigin="'+e.crossOrigin+'" ':"",l=e.loading?'loading="'+e.loading+'" ':"",u=e.draggable?'draggable="'+e.draggable+'" ':"";return"<picture>"+e.imageVariants.map((function(e){return(e.srcSetWebp?$(e,!0):"")+$(e)})).join("")+"<img "+l+d+s+a+i+t+n+r+o+u+'style="position:absolute;top:0;left:0;opacity:1;width:100%;height:100%;object-fit:cover;object-position:center"/></picture>'},I=l.default.forwardRef((function(e,t){var a=e.src,i=e.imageVariants,r=e.generateSources,n=e.spreadProps,d=e.ariaHidden,s=l.default.createElement(H,(0,o.default)({ref:t,src:a},n,{ariaHidden:d}));return i.length>1?l.default.createElement("picture",null,r(i),s):s})),H=l.default.forwardRef((function(e,t){var a=e.sizes,i=e.srcSet,r=e.src,n=e.style,d=e.onLoad,u=e.onError,c=e.loading,f=e.draggable,p=e.ariaHidden,g=(0,s.default)(e,["sizes","srcSet","src","style","onLoad","onError","loading","draggable","ariaHidden"]);return l.default.createElement("img",(0,o.default)({"aria-hidden":p,sizes:a,srcSet:i,src:r},g,{onLoad:d,onError:u,ref:t,loading:c,draggable:f,style:(0,o.default)({position:"absolute",top:0,left:0,width:"100%",height:"100%",objectFit:"cover",objectPosition:"center"},n)}))}));H.propTypes={style:u.default.object,onError:u.default.func,onLoad:u.default.func};var O=function(e){function t(t){var a;(a=e.call(this,t)||this).seenBefore=x&&h(t),a.isCritical="eager"===t.loading||t.critical,a.addNoScript=!(a.isCritical&&!t.fadeIn),a.useIOSupport=!b&&y&&!a.isCritical&&!a.seenBefore;var i=a.isCritical||x&&(b||!a.useIOSupport);return a.state={isVisible:i,imgLoaded:!1,imgCached:!1,fadeIn:!a.seenBefore&&t.fadeIn,isHydrated:!1},a.imageRef=l.default.createRef(),a.placeholderRef=t.placeholderRef||l.default.createRef(),a.handleImageLoaded=a.handleImageLoaded.bind((0,n.default)(a)),a.handleRef=a.handleRef.bind((0,n.default)(a)),a}(0,d.default)(t,e);var a=t.prototype;return a.componentDidMount=function(){if(this.setState({isHydrated:x}),this.state.isVisible&&"function"==typeof this.props.onStartLoad&&this.props.onStartLoad({wasCached:h(this.props)}),this.isCritical){var e=this.imageRef.current;e&&e.complete&&this.handleImageLoaded()}},a.componentWillUnmount=function(){this.cleanUpListeners&&this.cleanUpListeners()},a.handleRef=function(e){var t=this;this.useIOSupport&&e&&(this.cleanUpListeners=R(e,(function(){var e=h(t.props);t.state.isVisible||"function"!=typeof t.props.onStartLoad||t.props.onStartLoad({wasCached:e}),t.setState({isVisible:!0},(function(){t.setState({imgLoaded:e,imgCached:!(!t.imageRef.current||!t.imageRef.current.currentSrc)})}))})))},a.handleImageLoaded=function(){var e,t,a;e=this.props,t=c(e),(a=p(t))&&(m[a]=!0),this.setState({imgLoaded:!0}),this.props.onLoad&&this.props.onLoad()},a.render=function(){var e=c(this.props),t=e.title,a=e.alt,i=e.className,r=e.style,n=void 0===r?{}:r,d=e.imgStyle,s=void 0===d?{}:d,u=e.placeholderStyle,f=void 0===u?{}:u,p=e.placeholderClassName,m=e.fluid,h=e.fixed,b=e.backgroundColor,x=e.durationFadeIn,y=e.Tag,v=e.itemProp,w=e.loading,$=e.draggable,R=m||h;if(!R)return null;var O=!1===this.state.fadeIn||this.state.imgLoaded,V=!0===this.state.fadeIn&&!this.state.imgCached,k=(0,o.default)({opacity:O?1:0,transition:V?"opacity "+x+"ms":"none"},s),A="boolean"==typeof b?"lightgray":b,C={transitionDelay:x+"ms"},N=(0,o.default)({opacity:this.state.imgLoaded?0:1},V&&C,s,f),T={title:t,alt:this.state.isVisible?"":a,style:N,className:p,itemProp:v},_=this.state.isHydrated?g(R):R[0];if(m)return l.default.createElement(y,{className:(i||"")+" gatsby-image-wrapper",style:(0,o.default)({position:"relative",overflow:"hidden",maxWidth:_.maxWidth?_.maxWidth+"px":null,maxHeight:_.maxHeight?_.maxHeight+"px":null},n),ref:this.handleRef,key:"fluid-"+JSON.stringify(_.srcSet)},l.default.createElement(y,{"aria-hidden":!0,style:{width:"100%",paddingBottom:100/_.aspectRatio+"%"}}),A&&l.default.createElement(y,{"aria-hidden":!0,title:t,style:(0,o.default)({backgroundColor:A,position:"absolute",top:0,bottom:0,opacity:this.state.imgLoaded?0:1,right:0,left:0},V&&C)}),_.base64&&l.default.createElement(I,{ariaHidden:!0,ref:this.placeholderRef,src:_.base64,spreadProps:T,imageVariants:R,generateSources:L}),_.tracedSVG&&l.default.createElement(I,{ariaHidden:!0,ref:this.placeholderRef,src:_.tracedSVG,spreadProps:T,imageVariants:R,generateSources:E}),this.state.isVisible&&l.default.createElement("picture",null,S(R),l.default.createElement(H,{alt:a,title:t,sizes:_.sizes,src:_.src,crossOrigin:this.props.crossOrigin,srcSet:_.srcSet,style:k,ref:this.imageRef,onLoad:this.handleImageLoaded,onError:this.props.onError,itemProp:v,loading:w,draggable:$})),this.addNoScript&&l.default.createElement("noscript",{dangerouslySetInnerHTML:{__html:z((0,o.default)({alt:a,title:t,loading:w},_,{imageVariants:R}))}}));if(h){var j=(0,o.default)({position:"relative",overflow:"hidden",display:"inline-block",width:_.width,height:_.height},n);return"inherit"===n.display&&delete j.display,l.default.createElement(y,{className:(i||"")+" gatsby-image-wrapper",style:j,ref:this.handleRef,key:"fixed-"+JSON.stringify(_.srcSet)},A&&l.default.createElement(y,{"aria-hidden":!0,title:t,style:(0,o.default)({backgroundColor:A,width:_.width,opacity:this.state.imgLoaded?0:1,height:_.height},V&&C)}),_.base64&&l.default.createElement(I,{ariaHidden:!0,ref:this.placeholderRef,src:_.base64,spreadProps:T,imageVariants:R,generateSources:L}),_.tracedSVG&&l.default.createElement(I,{ariaHidden:!0,ref:this.placeholderRef,src:_.tracedSVG,spreadProps:T,imageVariants:R,generateSources:E}),this.state.isVisible&&l.default.createElement("picture",null,S(R),l.default.createElement(H,{alt:a,title:t,width:_.width,height:_.height,sizes:_.sizes,src:_.src,crossOrigin:this.props.crossOrigin,srcSet:_.srcSet,style:k,ref:this.imageRef,onLoad:this.handleImageLoaded,onError:this.props.onError,itemProp:v,loading:w,draggable:$})),this.addNoScript&&l.default.createElement("noscript",{dangerouslySetInnerHTML:{__html:z((0,o.default)({alt:a,title:t,loading:w},_,{imageVariants:R}))}}))}return null},t}(l.default.Component);O.defaultProps={fadeIn:!0,durationFadeIn:500,alt:"",Tag:"div",loading:"lazy"};var V=u.default.shape({width:u.default.number.isRequired,height:u.default.number.isRequired,src:u.default.string.isRequired,srcSet:u.default.string.isRequired,base64:u.default.string,tracedSVG:u.default.string,srcWebp:u.default.string,srcSetWebp:u.default.string,media:u.default.string}),k=u.default.shape({aspectRatio:u.default.number.isRequired,src:u.default.string.isRequired,srcSet:u.default.string.isRequired,sizes:u.default.string.isRequired,base64:u.default.string,tracedSVG:u.default.string,srcWebp:u.default.string,srcSetWebp:u.default.string,media:u.default.string,maxWidth:u.default.number,maxHeight:u.default.number});function A(e){return function(t,a,i){var r;if(!t.fixed&&!t.fluid)throw new Error("The prop `fluid` or `fixed` is marked as required in `"+i+"`, but their values are both `undefined`.");u.default.checkPropTypes(((r={})[a]=e,r),t,"prop",i)}}O.propTypes={resolutions:V,sizes:k,fixed:A(u.default.oneOfType([V,u.default.arrayOf(V)])),fluid:A(u.default.oneOfType([k,u.default.arrayOf(k)])),fadeIn:u.default.bool,durationFadeIn:u.default.number,title:u.default.string,alt:u.default.string,className:u.default.oneOfType([u.default.string,u.default.object]),critical:u.default.bool,crossOrigin:u.default.oneOfType([u.default.string,u.default.bool]),style:u.default.object,imgStyle:u.default.object,placeholderStyle:u.default.object,placeholderClassName:u.default.string,backgroundColor:u.default.oneOfType([u.default.string,u.default.bool]),onLoad:u.default.func,onError:u.default.func,onStartLoad:u.default.func,Tag:u.default.string,itemProp:u.default.string,loading:u.default.oneOf(["auto","lazy","eager"]),draggable:u.default.bool};var C=O;t.A=C},71614:function(e,t,a){var i=a(38267),r=a(3474),n=a(19407);t.A={datetext:i.AH`
  color: ${r.NG};
  font-size: ${(0,n.D0)("12px")};
  margin-bottom: 30px;
  padding-left:26px;
  padding-right:26px;
  ${n.$_.md`
    margin-bottom: 40px;
    padding-left:0px;
    padding-right:0px;
  `};
  `,extratools:i.AH`
  margin-top:15px;
  padding-left:26px;
  padding-right:26px;
  ${n.$_.md`
    margin-top:20px;
    padding-left:0px;
    padding-right:0px;
  `};
  `,back:i.AH`
  cursor: pointer;
  display:inline-block;
  padding:6px 20px;
  ${n.$_.md`
    padding:6px 25px;
  `};
  border-radius:4px;
  border: 1px solid ${r.NG};
  font-size: ${(0,n.D0)("14px")};
  color:${r.NG} !important;
  `,maintitle:i.AH`
  margin-bottom: 10px;
  font-size: ${(0,n.D0)("22px")};
  color: ${r.Jt};
  padding-left:26px;
  padding-right:26px;
  ${n.$_.sm`
    font-size: ${(0,n.D0)("24px")};
  `};
  ${n.$_.md`
    margin-bottom: 20px;
    padding-left:0px;
    padding-right:0px;
    font-size: ${(0,n.D0)("34px")};
  `};
  `,container:i.AH`
      margin-top: 40px;
      margin-bottom:60px;
    ${n.$_.sm`
      margin-top: 60px;
      margin-bottom:60px;
    `};
    ${n.$_.md`
      margin-top: 90px;
      margin-bottom:90px;
    `};
    width: auto;
  `,review:i.AH`
    padding-left:26px;
    padding-right:26px;
    font-size: ${(0,n.D0)("16px")};
    margin-top:30px;
    margin-bottom:30px;
    ${n.$_.sm`
      margin-top:40px;
      margin-bottom:40px;
      font-size: ${(0,n.D0)("18px")};
    `};
    ${n.$_.md`
      padding-left:0px;
      padding-right:0px;
      margin-top:50px;
      margin-bottom:50px;
      font-size: ${(0,n.D0)("22px")};
    `};
    color:${r.eF};

  `,content:i.AH`
    padding-left:26px;
    padding-right:26px;
    ${n.$_.md`
      padding-left:0px;
      padding-right:0px;
    `};
    font-size: ${(0,n.D0)("14px")};
   line-height:24px;
    a {
      color: ${r.NG};
    }
  `,image:i.AH`
    & img{
      border-radius: 12px;
    }

  `}},46690:function(e,t,a){var i=a(96540),r=a(38267);a(19407);const n=r.Ay.div`
  position: absolute;
  width: 100%;
  height: 100%;
  top: 0;
  left: 0;
  z-index: -1;
`;t.A=e=>{let{children:t}=e;return i.createElement(n,null,t)}},46525:function(e,t,a){var i=a(96540),r=a(64333),n=a(38267);const d=(0,n.Ay)(r.A)`
  width: 100%;
  height: 100%;
  object-fit: cover;
`,s=(0,n.Ay)("img")`
  width: 100%;
  height: 100%;
  object-fit: cover;
`;t.A=e=>{let{fluid:t,imgStyle:a,alt:r}=e;return"string"==typeof t||t instanceof String?i.createElement(s,{src:t,fluid:t,alt:r,style:a}):i.createElement(d,{src:t,fluid:t,alt:r,imgStyle:a})}},14745:function(e,t,a){var i=a(96540);t.A=e=>{let{content:t,className:a,pageUri:r}=e;const n={},d=[a];return["/parking"].includes(r)||["/cbx-shuttle"].includes(r)||(n.overflow="hidden"),i.createElement("div",{className:d.join(" "),style:n,dangerouslySetInnerHTML:{__html:t}})}}}]);
//# sourceMappingURL=e79132e5bb42f1bb07248821033726fb8ea4654b-c5ffb458813be4213182.js.map