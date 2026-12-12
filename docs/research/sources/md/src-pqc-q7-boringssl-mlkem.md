<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>include/openssl/mlkem.h - boringssl - Git at Google</title>

  <link rel="icon" href="/+static/favicon.ico" sizes="any">
  <link rel="icon" type="image/svg+xml" href="/+static/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="/+static/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/+static/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/+static/apple-touch-icon.png">
  <link rel="stylesheet" href="/+static/base.css" type="text/css">
  
    <link rel="stylesheet" href="/+static/prettify/prettify.css" type="text/css">
  
  
    
    
      <!-- default customHeadTagPart -->
    
  
  
    <script nonce="1UZkqVvwSNxd9gu1D2NFVg">// Copyright (C) 2026 Google Inc. All Rights Reserved.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

(function() {
  try {
    let t = localStorage.getItem('gitiles-theme');
    if (!t) {
      const m = document.cookie.match(/(?:^|; )gitiles-theme=([^;]*)/);
      if (m) {
        t = decodeURIComponent(m[1]);
      }
    }
    if (t === 'dark' || t === 'light') {
      document.documentElement.setAttribute('data-theme', t);
    }
  } catch (e) {}
})();
</script>
  
</head>
<body class="Site">
  
    <header class="Site-header">
      <div class="Header">
        
    
      
    
      <style>
        .Header-image--dark {
          display: none;
        }
        html[data-theme="dark"] .Header-image--light {
          display: none;
        }
        html[data-theme="dark"] .Header-image--dark {
          display: inline-block;
        }
        @media (prefers-color-scheme: dark) {
          :root:not([data-theme="light"]) .Header-image--light {
            display: none;
          }
          :root:not([data-theme="light"]) .Header-image--dark {
            display: inline-block;
          }
        }
      </style>
      <a class="Header-image" href="/">
        <img class="Header-image--light"
             src="//www.gstatic.com/images/branding/lockups/2x/lockup_git_color_108x24dp.png"
             width="108" height="24"
             alt="Google Git">
        <img class="Header-image--dark"
             src="//www.gstatic.com/images/branding/lockups/2x/lockup_git_light_color_108x24dp.png"
             width="108" height="24"
             alt="Google Git">
      </a>
    
    
  
    
    
  

        <div class="Header-menu">
          
            <a class="Header-menuItem" href="https://accounts.google.com/AccountChooser?faa=1&amp;continue=https://boringssl.googlesource.com/login/boringssl/%2B/refs/heads/main/include/openssl/mlkem.h">Sign in</a>
            
          
          
    
  
          
    <button class="Header-menuItem Header-themeToggle" id="gitiles-theme-toggle" type="button" title="Toggle theme (Auto / Dark / Light)" aria-label="Toggle theme">
      <span class="Header-themeIcon" aria-hidden="true">&#9681;</span>
      <span class="Header-themeLabel">Theme</span>
    </button>
    <script nonce="1UZkqVvwSNxd9gu1D2NFVg">// Copyright (C) 2026 Google Inc. All Rights Reserved.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

(function() {
  function getTheme() {
    try {
      const t = localStorage.getItem('gitiles-theme');
      if (t) {
        return t;
      }
    } catch (e) {}
    try {
      const m = document.cookie.match(/(?:^|; )gitiles-theme=([^;]*)/);
      if (m) {
        return decodeURIComponent(m[1]);
      }
    } catch (e) {}
    return 'auto';
  }

  function applyTheme(theme) {
    if (theme === 'dark' || theme === 'light') {
      document.documentElement.setAttribute('data-theme', theme);
    } else {
      document.documentElement.removeAttribute('data-theme');
    }
  }

  function updateButton(btn, theme) {
    const icon = btn.querySelector('.Header-themeIcon');
    const label = btn.querySelector('.Header-themeLabel');
    if (theme === 'dark') {
      if (icon) {
        icon.textContent = '\u263E';
      }
      if (label) {
        label.textContent = 'Dark';
      }
      btn.title = 'Theme: Dark (click to switch to Light)';
    } else if (theme === 'light') {
      if (icon) {
        icon.textContent = '\u2600';
      }
      if (label) {
        label.textContent = 'Light';
      }
      btn.title = 'Theme: Light (click to switch to Auto)';
    } else {
      if (icon) {
        icon.textContent = '\u25D1';
      }
      if (label) {
        label.textContent = 'Auto';
      }
      btn.title = 'Theme: Auto (click to switch to Dark)';
    }
    btn.setAttribute('aria-label', btn.title);
  }

  function initToggle() {
    const btn = document.getElementById('gitiles-theme-toggle');
    if (!btn) {
      return;
    }
    const current = getTheme();
    updateButton(btn, current);
    btn.onclick = function() {
      const cur = getTheme();
      const next = (cur === 'auto') ? 'dark' : ((cur === 'dark') ? 'light' : 'auto');
      applyTheme(next);
      try {
        localStorage.setItem('gitiles-theme', next);
      } catch (e) {}
      try {
        document.cookie = 'gitiles-theme=' + encodeURIComponent(next) + ';path=/;max-age=31536000;SameSite=Lax';
      } catch (e) {}
      updateButton(btn, next);
    };
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initToggle);
  } else {
    initToggle();
  }
})();
</script>
  
        </div>
      </div>
    </header>
    
    
  
  
  <div class="Site-content">
    <div class="Container">
      
    <div class="Breadcrumbs"><a class="Breadcrumbs-crumb" href="/?format=HTML">boringssl</a><span class="Breadcrumbs-sep">/</span><a class="Breadcrumbs-crumb" href="/boringssl/">boringssl</a><span class="Breadcrumbs-sep">/</span><a class="Breadcrumbs-crumb" href="/boringssl/+/refs/heads/main">refs/heads/main</a><span class="Breadcrumbs-sep">/</span><a class="Breadcrumbs-crumb" href="/boringssl/+/refs/heads/main/">.</a><span class="Breadcrumbs-sep">/</span><a class="Breadcrumbs-crumb" href="/boringssl/+/refs/heads/main/include">include</a><span class="Breadcrumbs-sep">/</span><a class="Breadcrumbs-crumb" href="/boringssl/+/refs/heads/main/include/openssl">openssl</a><span class="Breadcrumbs-sep">/</span><span class="Breadcrumbs-crumb">mlkem.h</span></div>
  
      
      
      
    <div class="u-sha1 u-monospace BlobSha1">blob: 89c2247541be6f2e1a162ed90396340bc8b36e03 [<a href="/boringssl/+/refs/heads/main/include/openssl/mlkem.h">file</a>] [<a href="https://boringssl-review.googlesource.com/admin/repos/edit/repo/boringssl/branch/refs/heads/main/file/include/openssl/mlkem.h">edit</a>]</div>
    
      
        <table class="FileContents">
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="1"></td>
            <td class="FileContents-lineContents" id="1"><span class="com">// Copyright 2024 The BoringSSL Authors</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="2"></td>
            <td class="FileContents-lineContents" id="2"><span class="com">//</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="3"></td>
            <td class="FileContents-lineContents" id="3"><span class="com">// Licensed under the Apache License, Version 2.0 (the &quot;License&quot;);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="4"></td>
            <td class="FileContents-lineContents" id="4"><span class="com">// you may not use this file except in compliance with the License.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="5"></td>
            <td class="FileContents-lineContents" id="5"><span class="com">// You may obtain a copy of the License at</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="6"></td>
            <td class="FileContents-lineContents" id="6"><span class="com">//</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="7"></td>
            <td class="FileContents-lineContents" id="7"><span class="com">//     https://www.apache.org/licenses/LICENSE-2.0</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="8"></td>
            <td class="FileContents-lineContents" id="8"><span class="com">//</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="9"></td>
            <td class="FileContents-lineContents" id="9"><span class="com">// Unless required by applicable law or agreed to in writing, software</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="10"></td>
            <td class="FileContents-lineContents" id="10"><span class="com">// distributed under the License is distributed on an &quot;AS IS&quot; BASIS,</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="11"></td>
            <td class="FileContents-lineContents" id="11"><span class="com">// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="12"></td>
            <td class="FileContents-lineContents" id="12"><span class="com">// See the License for the specific language governing permissions and</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="13"></td>
            <td class="FileContents-lineContents" id="13"><span class="com">// limitations under the License.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="14"></td>
            <td class="FileContents-lineContents" id="14"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="15"></td>
            <td class="FileContents-lineContents" id="15"><span class="com">#ifndef</span><span class="pln"> OPENSSL_HEADER_MLKEM_H</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="16"></td>
            <td class="FileContents-lineContents" id="16"><span class="com">#define</span><span class="pln"> OPENSSL_HEADER_MLKEM_H</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="17"></td>
            <td class="FileContents-lineContents" id="17"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="18"></td>
            <td class="FileContents-lineContents" id="18"><span class="com">#include</span><span class="pln"> </span><span class="str">&lt;openssl/base.h&gt;</span><span class="pln">   </span><span class="com">// IWYU pragma: export</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="19"></td>
            <td class="FileContents-lineContents" id="19"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="20"></td>
            <td class="FileContents-lineContents" id="20"><span class="com">#if defined(__cplusplus)</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="21"></td>
            <td class="FileContents-lineContents" id="21"><span class="kwd">extern</span><span class="pln"> </span><span class="str">&quot;C&quot;</span><span class="pln"> </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="22"></td>
            <td class="FileContents-lineContents" id="22"><span class="com">#endif</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="23"></td>
            <td class="FileContents-lineContents" id="23"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="24"></td>
            <td class="FileContents-lineContents" id="24"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="25"></td>
            <td class="FileContents-lineContents" id="25"><span class="com">// ML-KEM-768.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="26"></td>
            <td class="FileContents-lineContents" id="26"><span class="com">//</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="27"></td>
            <td class="FileContents-lineContents" id="27"><span class="com">// This implements the Module-Lattice-Based Key-Encapsulation Mechanism from</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="28"></td>
            <td class="FileContents-lineContents" id="28"><span class="com">// https://csrc.nist.gov/pubs/fips/203/final</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="29"></td>
            <td class="FileContents-lineContents" id="29"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="30"></td>
            <td class="FileContents-lineContents" id="30"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="31"></td>
            <td class="FileContents-lineContents" id="31"><span class="com">// MLKEM768_public_key contains an ML-KEM-768 public key. The contents of this</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="32"></td>
            <td class="FileContents-lineContents" id="32"><span class="com">// object should never leave the address space since the format is unstable.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="33"></td>
            <td class="FileContents-lineContents" id="33"><span class="kwd">struct</span><span class="pln"> MLKEM768_public_key </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="34"></td>
            <td class="FileContents-lineContents" id="34"><span class="pln">  </span><span class="kwd">union</span><span class="pln"> </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="35"></td>
            <td class="FileContents-lineContents" id="35"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> bytes</span><span class="pun">[</span><span class="lit">512</span><span class="pln"> </span><span class="pun">*</span><span class="pln"> </span><span class="pun">(</span><span class="lit">3</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">9</span><span class="pun">)</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pun">];</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="36"></td>
            <td class="FileContents-lineContents" id="36"><span class="pln">    </span><span class="typ">uint16_t</span><span class="pln"> alignment</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="37"></td>
            <td class="FileContents-lineContents" id="37"><span class="pln">  </span><span class="pun">}</span><span class="pln"> opaque</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="38"></td>
            <td class="FileContents-lineContents" id="38"><span class="pun">};</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="39"></td>
            <td class="FileContents-lineContents" id="39"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="40"></td>
            <td class="FileContents-lineContents" id="40"><span class="com">// MLKEM768_private_key contains an ML-KEM-768 private key. The contents of this</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="41"></td>
            <td class="FileContents-lineContents" id="41"><span class="com">// object should never leave the address space since the format is unstable.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="42"></td>
            <td class="FileContents-lineContents" id="42"><span class="kwd">struct</span><span class="pln"> MLKEM768_private_key </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="43"></td>
            <td class="FileContents-lineContents" id="43"><span class="pln">  </span><span class="kwd">union</span><span class="pln"> </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="44"></td>
            <td class="FileContents-lineContents" id="44"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> bytes</span><span class="pun">[</span><span class="lit">512</span><span class="pln"> </span><span class="pun">*</span><span class="pln"> </span><span class="pun">(</span><span class="lit">3</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">3</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">9</span><span class="pun">)</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pun">];</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="45"></td>
            <td class="FileContents-lineContents" id="45"><span class="pln">    </span><span class="typ">uint16_t</span><span class="pln"> alignment</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="46"></td>
            <td class="FileContents-lineContents" id="46"><span class="pln">  </span><span class="pun">}</span><span class="pln"> opaque</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="47"></td>
            <td class="FileContents-lineContents" id="47"><span class="pun">};</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="48"></td>
            <td class="FileContents-lineContents" id="48"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="49"></td>
            <td class="FileContents-lineContents" id="49"><span class="com">// MLKEM768_PUBLIC_KEY_BYTES is the number of bytes in an encoded ML-KEM-768</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="50"></td>
            <td class="FileContents-lineContents" id="50"><span class="com">// public key.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="51"></td>
            <td class="FileContents-lineContents" id="51"><span class="com">#define</span><span class="pln"> MLKEM768_PUBLIC_KEY_BYTES </span><span class="lit">1184</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="52"></td>
            <td class="FileContents-lineContents" id="52"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="53"></td>
            <td class="FileContents-lineContents" id="53"><span class="com">// MLKEM_SEED_BYTES is the number of bytes in an ML-KEM seed.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="54"></td>
            <td class="FileContents-lineContents" id="54"><span class="com">#define</span><span class="pln"> MLKEM_SEED_BYTES </span><span class="lit">64</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="55"></td>
            <td class="FileContents-lineContents" id="55"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="56"></td>
            <td class="FileContents-lineContents" id="56"><span class="com">// MLKEM768_generate_key generates a random public/private key pair, writes the</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="57"></td>
            <td class="FileContents-lineContents" id="57"><span class="com">// encoded public key to `out_encoded_public_key` and sets `out_private_key` to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="58"></td>
            <td class="FileContents-lineContents" id="58"><span class="com">// the private key. If `optional_out_seed` is not NULL then the seed used to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="59"></td>
            <td class="FileContents-lineContents" id="59"><span class="com">// generate the private key is written to it.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="60"></td>
            <td class="FileContents-lineContents" id="60"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">void</span><span class="pln"> MLKEM768_generate_key</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="61"></td>
            <td class="FileContents-lineContents" id="61"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_encoded_public_key</span><span class="pun">[</span><span class="pln">MLKEM768_PUBLIC_KEY_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="62"></td>
            <td class="FileContents-lineContents" id="62"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> optional_out_seed</span><span class="pun">[</span><span class="pln">MLKEM_SEED_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="63"></td>
            <td class="FileContents-lineContents" id="63"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM768_private_key </span><span class="pun">*</span><span class="pln">out_private_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="64"></td>
            <td class="FileContents-lineContents" id="64"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="65"></td>
            <td class="FileContents-lineContents" id="65"><span class="com">// MLKEM768_private_key_from_seed derives a private key from a seed that was</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="66"></td>
            <td class="FileContents-lineContents" id="66"><span class="com">// generated by `MLKEM768_generate_key`. It fails and returns 0 if `seed_len` is</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="67"></td>
            <td class="FileContents-lineContents" id="67"><span class="com">// incorrect, otherwise it writes `*out_private_key` and returns 1.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="68"></td>
            <td class="FileContents-lineContents" id="68"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM768_private_key_from_seed</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="69"></td>
            <td class="FileContents-lineContents" id="69"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM768_private_key </span><span class="pun">*</span><span class="pln">out_private_key</span><span class="pun">,</span><span class="pln"> </span><span class="kwd">const</span><span class="pln"> </span><span class="typ">uint8_t</span><span class="pln"> </span><span class="pun">*</span><span class="pln">seed</span><span class="pun">,</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="70"></td>
            <td class="FileContents-lineContents" id="70"><span class="pln">    </span><span class="typ">size_t</span><span class="pln"> seed_len</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="71"></td>
            <td class="FileContents-lineContents" id="71"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="72"></td>
            <td class="FileContents-lineContents" id="72"><span class="com">// MLKEM768_public_from_private sets `*out_public_key` to the public key that</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="73"></td>
            <td class="FileContents-lineContents" id="73"><span class="com">// corresponds to `private_key`. (This is faster than parsing the output of</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="74"></td>
            <td class="FileContents-lineContents" id="74"><span class="com">// `MLKEM768_generate_key` if, for some reason, you need to encapsulate to a key</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="75"></td>
            <td class="FileContents-lineContents" id="75"><span class="com">// that was just generated.)</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="76"></td>
            <td class="FileContents-lineContents" id="76"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">void</span><span class="pln"> MLKEM768_public_from_private</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="77"></td>
            <td class="FileContents-lineContents" id="77"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM768_public_key </span><span class="pun">*</span><span class="pln">out_public_key</span><span class="pun">,</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="78"></td>
            <td class="FileContents-lineContents" id="78"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM768_private_key </span><span class="pun">*</span><span class="pln">private_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="79"></td>
            <td class="FileContents-lineContents" id="79"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="80"></td>
            <td class="FileContents-lineContents" id="80"><span class="com">// MLKEM768_CIPHERTEXT_BYTES is number of bytes in the ML-KEM-768 ciphertext.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="81"></td>
            <td class="FileContents-lineContents" id="81"><span class="com">#define</span><span class="pln"> MLKEM768_CIPHERTEXT_BYTES </span><span class="lit">1088</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="82"></td>
            <td class="FileContents-lineContents" id="82"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="83"></td>
            <td class="FileContents-lineContents" id="83"><span class="com">// MLKEM_SHARED_SECRET_BYTES is the number of bytes in an ML-KEM shared secret.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="84"></td>
            <td class="FileContents-lineContents" id="84"><span class="com">#define</span><span class="pln"> MLKEM_SHARED_SECRET_BYTES </span><span class="lit">32</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="85"></td>
            <td class="FileContents-lineContents" id="85"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="86"></td>
            <td class="FileContents-lineContents" id="86"><span class="com">// MLKEM768_encap encrypts a random shared secret for `public_key`, writes the</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="87"></td>
            <td class="FileContents-lineContents" id="87"><span class="com">// ciphertext to `out_ciphertext`, and writes the random shared secret to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="88"></td>
            <td class="FileContents-lineContents" id="88"><span class="com">// `out_shared_secret`.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="89"></td>
            <td class="FileContents-lineContents" id="89"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">void</span><span class="pln"> MLKEM768_encap</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="90"></td>
            <td class="FileContents-lineContents" id="90"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_ciphertext</span><span class="pun">[</span><span class="pln">MLKEM768_CIPHERTEXT_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="91"></td>
            <td class="FileContents-lineContents" id="91"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_shared_secret</span><span class="pun">[</span><span class="pln">MLKEM_SHARED_SECRET_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="92"></td>
            <td class="FileContents-lineContents" id="92"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM768_public_key </span><span class="pun">*</span><span class="pln">public_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="93"></td>
            <td class="FileContents-lineContents" id="93"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="94"></td>
            <td class="FileContents-lineContents" id="94"><span class="com">// MLKEM768_decap decrypts a shared secret from `ciphertext` using `private_key`</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="95"></td>
            <td class="FileContents-lineContents" id="95"><span class="com">// and writes it to `out_shared_secret`. If `ciphertext_len` is incorrect it</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="96"></td>
            <td class="FileContents-lineContents" id="96"><span class="com">// returns 0, otherwise it returns 1. If `ciphertext` is invalid (but of the</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="97"></td>
            <td class="FileContents-lineContents" id="97"><span class="com">// correct length), `out_shared_secret` is filled with a key that will always be</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="98"></td>
            <td class="FileContents-lineContents" id="98"><span class="com">// the same for the same `ciphertext` and `private_key`, but which appears to be</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="99"></td>
            <td class="FileContents-lineContents" id="99"><span class="com">// random unless one has access to `private_key`. These alternatives occur in</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="100"></td>
            <td class="FileContents-lineContents" id="100"><span class="com">// constant time. Any subsequent symmetric encryption using `out_shared_secret`</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="101"></td>
            <td class="FileContents-lineContents" id="101"><span class="com">// must use an authenticated encryption scheme in order to discover the</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="102"></td>
            <td class="FileContents-lineContents" id="102"><span class="com">// decapsulation failure.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="103"></td>
            <td class="FileContents-lineContents" id="103"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM768_decap</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="104"></td>
            <td class="FileContents-lineContents" id="104"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_shared_secret</span><span class="pun">[</span><span class="pln">MLKEM_SHARED_SECRET_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="105"></td>
            <td class="FileContents-lineContents" id="105"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="typ">uint8_t</span><span class="pln"> </span><span class="pun">*</span><span class="pln">ciphertext</span><span class="pun">,</span><span class="pln"> </span><span class="typ">size_t</span><span class="pln"> ciphertext_len</span><span class="pun">,</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="106"></td>
            <td class="FileContents-lineContents" id="106"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM768_private_key </span><span class="pun">*</span><span class="pln">private_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="107"></td>
            <td class="FileContents-lineContents" id="107"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="108"></td>
            <td class="FileContents-lineContents" id="108"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="109"></td>
            <td class="FileContents-lineContents" id="109"><span class="com">// Serialisation of keys.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="110"></td>
            <td class="FileContents-lineContents" id="110"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="111"></td>
            <td class="FileContents-lineContents" id="111"><span class="com">// MLKEM768_marshal_public_key serializes `public_key` to `out` in the standard</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="112"></td>
            <td class="FileContents-lineContents" id="112"><span class="com">// format for ML-KEM-768 public keys. It returns one on success or zero on</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="113"></td>
            <td class="FileContents-lineContents" id="113"><span class="com">// allocation error.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="114"></td>
            <td class="FileContents-lineContents" id="114"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM768_marshal_public_key</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="115"></td>
            <td class="FileContents-lineContents" id="115"><span class="pln">    CBB </span><span class="pun">*</span><span class="kwd">out</span><span class="pun">,</span><span class="pln"> </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM768_public_key </span><span class="pun">*</span><span class="pln">public_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="116"></td>
            <td class="FileContents-lineContents" id="116"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="117"></td>
            <td class="FileContents-lineContents" id="117"><span class="com">// MLKEM768_parse_public_key parses a public key, in the format generated by</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="118"></td>
            <td class="FileContents-lineContents" id="118"><span class="com">// `MLKEM768_marshal_public_key`, from `in` and writes the result to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="119"></td>
            <td class="FileContents-lineContents" id="119"><span class="com">// `out_public_key`. It returns one on success or zero on parse error or if</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="120"></td>
            <td class="FileContents-lineContents" id="120"><span class="com">// there are trailing bytes in `in`.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="121"></td>
            <td class="FileContents-lineContents" id="121"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM768_parse_public_key</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="122"></td>
            <td class="FileContents-lineContents" id="122"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM768_public_key </span><span class="pun">*</span><span class="pln">out_public_key</span><span class="pun">,</span><span class="pln"> CBS </span><span class="pun">*</span><span class="kwd">in</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="123"></td>
            <td class="FileContents-lineContents" id="123"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="124"></td>
            <td class="FileContents-lineContents" id="124"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="125"></td>
            <td class="FileContents-lineContents" id="125"><span class="com">// ML-KEM-1024</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="126"></td>
            <td class="FileContents-lineContents" id="126"><span class="com">//</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="127"></td>
            <td class="FileContents-lineContents" id="127"><span class="com">// ML-KEM-1024 also exists. You should prefer ML-KEM-768 where possible.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="128"></td>
            <td class="FileContents-lineContents" id="128"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="129"></td>
            <td class="FileContents-lineContents" id="129"><span class="com">// MLKEM1024_public_key contains an ML-KEM-1024 public key. The contents of this</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="130"></td>
            <td class="FileContents-lineContents" id="130"><span class="com">// object should never leave the address space since the format is unstable.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="131"></td>
            <td class="FileContents-lineContents" id="131"><span class="kwd">struct</span><span class="pln"> MLKEM1024_public_key </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="132"></td>
            <td class="FileContents-lineContents" id="132"><span class="pln">  </span><span class="kwd">union</span><span class="pln"> </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="133"></td>
            <td class="FileContents-lineContents" id="133"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> bytes</span><span class="pun">[</span><span class="lit">512</span><span class="pln"> </span><span class="pun">*</span><span class="pln"> </span><span class="pun">(</span><span class="lit">4</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">16</span><span class="pun">)</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pun">];</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="134"></td>
            <td class="FileContents-lineContents" id="134"><span class="pln">    </span><span class="typ">uint16_t</span><span class="pln"> alignment</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="135"></td>
            <td class="FileContents-lineContents" id="135"><span class="pln">  </span><span class="pun">}</span><span class="pln"> opaque</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="136"></td>
            <td class="FileContents-lineContents" id="136"><span class="pun">};</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="137"></td>
            <td class="FileContents-lineContents" id="137"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="138"></td>
            <td class="FileContents-lineContents" id="138"><span class="com">// MLKEM1024_private_key contains a ML-KEM-1024 private key. The contents of</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="139"></td>
            <td class="FileContents-lineContents" id="139"><span class="com">// this object should never leave the address space since the format is</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="140"></td>
            <td class="FileContents-lineContents" id="140"><span class="com">// unstable.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="141"></td>
            <td class="FileContents-lineContents" id="141"><span class="kwd">struct</span><span class="pln"> MLKEM1024_private_key </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="142"></td>
            <td class="FileContents-lineContents" id="142"><span class="pln">  </span><span class="kwd">union</span><span class="pln"> </span><span class="pun">{</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="143"></td>
            <td class="FileContents-lineContents" id="143"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> bytes</span><span class="pun">[</span><span class="lit">512</span><span class="pln"> </span><span class="pun">*</span><span class="pln"> </span><span class="pun">(</span><span class="lit">4</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">4</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">16</span><span class="pun">)</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pln"> </span><span class="pun">+</span><span class="pln"> </span><span class="lit">32</span><span class="pun">];</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="144"></td>
            <td class="FileContents-lineContents" id="144"><span class="pln">    </span><span class="typ">uint16_t</span><span class="pln"> alignment</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="145"></td>
            <td class="FileContents-lineContents" id="145"><span class="pln">  </span><span class="pun">}</span><span class="pln"> opaque</span><span class="pun">;</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="146"></td>
            <td class="FileContents-lineContents" id="146"><span class="pun">};</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="147"></td>
            <td class="FileContents-lineContents" id="147"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="148"></td>
            <td class="FileContents-lineContents" id="148"><span class="com">// MLKEM1024_PUBLIC_KEY_BYTES is the number of bytes in an encoded ML-KEM-1024</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="149"></td>
            <td class="FileContents-lineContents" id="149"><span class="com">// public key.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="150"></td>
            <td class="FileContents-lineContents" id="150"><span class="com">#define</span><span class="pln"> MLKEM1024_PUBLIC_KEY_BYTES </span><span class="lit">1568</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="151"></td>
            <td class="FileContents-lineContents" id="151"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="152"></td>
            <td class="FileContents-lineContents" id="152"><span class="com">// MLKEM1024_generate_key generates a random public/private key pair, writes the</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="153"></td>
            <td class="FileContents-lineContents" id="153"><span class="com">// encoded public key to `out_encoded_public_key` and sets `out_private_key` to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="154"></td>
            <td class="FileContents-lineContents" id="154"><span class="com">// the private key. If `optional_out_seed` is not NULL then the seed used to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="155"></td>
            <td class="FileContents-lineContents" id="155"><span class="com">// generate the private key is written to it.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="156"></td>
            <td class="FileContents-lineContents" id="156"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">void</span><span class="pln"> MLKEM1024_generate_key</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="157"></td>
            <td class="FileContents-lineContents" id="157"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_encoded_public_key</span><span class="pun">[</span><span class="pln">MLKEM1024_PUBLIC_KEY_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="158"></td>
            <td class="FileContents-lineContents" id="158"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> optional_out_seed</span><span class="pun">[</span><span class="pln">MLKEM_SEED_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="159"></td>
            <td class="FileContents-lineContents" id="159"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_private_key </span><span class="pun">*</span><span class="pln">out_private_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="160"></td>
            <td class="FileContents-lineContents" id="160"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="161"></td>
            <td class="FileContents-lineContents" id="161"><span class="com">// MLKEM1024_private_key_from_seed derives a private key from a seed that was</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="162"></td>
            <td class="FileContents-lineContents" id="162"><span class="com">// generated by `MLKEM1024_generate_key`. It fails and returns 0 if `seed_len`</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="163"></td>
            <td class="FileContents-lineContents" id="163"><span class="com">// is incorrect, otherwise it writes `*out_private_key` and returns 1.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="164"></td>
            <td class="FileContents-lineContents" id="164"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM1024_private_key_from_seed</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="165"></td>
            <td class="FileContents-lineContents" id="165"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_private_key </span><span class="pun">*</span><span class="pln">out_private_key</span><span class="pun">,</span><span class="pln"> </span><span class="kwd">const</span><span class="pln"> </span><span class="typ">uint8_t</span><span class="pln"> </span><span class="pun">*</span><span class="pln">seed</span><span class="pun">,</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="166"></td>
            <td class="FileContents-lineContents" id="166"><span class="pln">    </span><span class="typ">size_t</span><span class="pln"> seed_len</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="167"></td>
            <td class="FileContents-lineContents" id="167"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="168"></td>
            <td class="FileContents-lineContents" id="168"><span class="com">// MLKEM1024_public_from_private sets `*out_public_key` to the public key that</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="169"></td>
            <td class="FileContents-lineContents" id="169"><span class="com">// corresponds to `private_key`. (This is faster than parsing the output of</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="170"></td>
            <td class="FileContents-lineContents" id="170"><span class="com">// `MLKEM1024_generate_key` if, for some reason, you need to encapsulate to a</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="171"></td>
            <td class="FileContents-lineContents" id="171"><span class="com">// key that was just generated.)</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="172"></td>
            <td class="FileContents-lineContents" id="172"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">void</span><span class="pln"> MLKEM1024_public_from_private</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="173"></td>
            <td class="FileContents-lineContents" id="173"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_public_key </span><span class="pun">*</span><span class="pln">out_public_key</span><span class="pun">,</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="174"></td>
            <td class="FileContents-lineContents" id="174"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_private_key </span><span class="pun">*</span><span class="pln">private_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="175"></td>
            <td class="FileContents-lineContents" id="175"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="176"></td>
            <td class="FileContents-lineContents" id="176"><span class="com">// MLKEM1024_CIPHERTEXT_BYTES is number of bytes in the ML-KEM-1024 ciphertext.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="177"></td>
            <td class="FileContents-lineContents" id="177"><span class="com">#define</span><span class="pln"> MLKEM1024_CIPHERTEXT_BYTES </span><span class="lit">1568</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="178"></td>
            <td class="FileContents-lineContents" id="178"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="179"></td>
            <td class="FileContents-lineContents" id="179"><span class="com">// MLKEM1024_encap encrypts a random shared secret for `public_key`, writes the</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="180"></td>
            <td class="FileContents-lineContents" id="180"><span class="com">// ciphertext to `out_ciphertext`, and writes the random shared secret to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="181"></td>
            <td class="FileContents-lineContents" id="181"><span class="com">// `out_shared_secret`.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="182"></td>
            <td class="FileContents-lineContents" id="182"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">void</span><span class="pln"> MLKEM1024_encap</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="183"></td>
            <td class="FileContents-lineContents" id="183"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_ciphertext</span><span class="pun">[</span><span class="pln">MLKEM1024_CIPHERTEXT_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="184"></td>
            <td class="FileContents-lineContents" id="184"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_shared_secret</span><span class="pun">[</span><span class="pln">MLKEM_SHARED_SECRET_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="185"></td>
            <td class="FileContents-lineContents" id="185"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_public_key </span><span class="pun">*</span><span class="pln">public_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="186"></td>
            <td class="FileContents-lineContents" id="186"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="187"></td>
            <td class="FileContents-lineContents" id="187"><span class="com">// MLKEM1024_decap decrypts a shared secret from `ciphertext` using</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="188"></td>
            <td class="FileContents-lineContents" id="188"><span class="com">// `private_key` and writes it to `out_shared_secret`. If `ciphertext_len` is</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="189"></td>
            <td class="FileContents-lineContents" id="189"><span class="com">// incorrect it returns 0, otherwise it returns 1. If `ciphertext` is invalid</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="190"></td>
            <td class="FileContents-lineContents" id="190"><span class="com">// (but of the correct length), `out_shared_secret` is filled with a key that</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="191"></td>
            <td class="FileContents-lineContents" id="191"><span class="com">// will always be the same for the same `ciphertext` and `private_key`, but</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="192"></td>
            <td class="FileContents-lineContents" id="192"><span class="com">// which appears to be random unless one has access to `private_key`. These</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="193"></td>
            <td class="FileContents-lineContents" id="193"><span class="com">// alternatives occur in constant time. Any subsequent symmetric encryption</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="194"></td>
            <td class="FileContents-lineContents" id="194"><span class="com">// using `out_shared_secret` must use an authenticated encryption scheme in</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="195"></td>
            <td class="FileContents-lineContents" id="195"><span class="com">// order to discover the decapsulation failure.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="196"></td>
            <td class="FileContents-lineContents" id="196"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM1024_decap</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="197"></td>
            <td class="FileContents-lineContents" id="197"><span class="pln">    </span><span class="typ">uint8_t</span><span class="pln"> out_shared_secret</span><span class="pun">[</span><span class="pln">MLKEM_SHARED_SECRET_BYTES</span><span class="pun">],</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="198"></td>
            <td class="FileContents-lineContents" id="198"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="typ">uint8_t</span><span class="pln"> </span><span class="pun">*</span><span class="pln">ciphertext</span><span class="pun">,</span><span class="pln"> </span><span class="typ">size_t</span><span class="pln"> ciphertext_len</span><span class="pun">,</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="199"></td>
            <td class="FileContents-lineContents" id="199"><span class="pln">    </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_private_key </span><span class="pun">*</span><span class="pln">private_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="200"></td>
            <td class="FileContents-lineContents" id="200"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="201"></td>
            <td class="FileContents-lineContents" id="201"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="202"></td>
            <td class="FileContents-lineContents" id="202"><span class="com">// Serialisation of ML-KEM-1024 keys.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="203"></td>
            <td class="FileContents-lineContents" id="203"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="204"></td>
            <td class="FileContents-lineContents" id="204"><span class="com">// MLKEM1024_marshal_public_key serializes `public_key` to `out` in the standard</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="205"></td>
            <td class="FileContents-lineContents" id="205"><span class="com">// format for ML-KEM-1024 public keys. It returns one on success or zero on</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="206"></td>
            <td class="FileContents-lineContents" id="206"><span class="com">// allocation error.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="207"></td>
            <td class="FileContents-lineContents" id="207"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM1024_marshal_public_key</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="208"></td>
            <td class="FileContents-lineContents" id="208"><span class="pln">    CBB </span><span class="pun">*</span><span class="kwd">out</span><span class="pun">,</span><span class="pln"> </span><span class="kwd">const</span><span class="pln"> </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_public_key </span><span class="pun">*</span><span class="pln">public_key</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="209"></td>
            <td class="FileContents-lineContents" id="209"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="210"></td>
            <td class="FileContents-lineContents" id="210"><span class="com">// MLKEM1024_parse_public_key parses a public key, in the format generated by</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="211"></td>
            <td class="FileContents-lineContents" id="211"><span class="com">// `MLKEM1024_marshal_public_key`, from `in` and writes the result to</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="212"></td>
            <td class="FileContents-lineContents" id="212"><span class="com">// `out_public_key`. It returns one on success or zero on parse error or if</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="213"></td>
            <td class="FileContents-lineContents" id="213"><span class="com">// there are trailing bytes in `in`.</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="214"></td>
            <td class="FileContents-lineContents" id="214"><span class="pln">OPENSSL_EXPORT </span><span class="kwd">int</span><span class="pln"> MLKEM1024_parse_public_key</span><span class="pun">(</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="215"></td>
            <td class="FileContents-lineContents" id="215"><span class="pln">    </span><span class="kwd">struct</span><span class="pln"> MLKEM1024_public_key </span><span class="pun">*</span><span class="pln">out_public_key</span><span class="pun">,</span><span class="pln"> CBS </span><span class="pun">*</span><span class="kwd">in</span><span class="pun">);</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="216"></td>
            <td class="FileContents-lineContents" id="216"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="217"></td>
            <td class="FileContents-lineContents" id="217"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="218"></td>
            <td class="FileContents-lineContents" id="218"><span class="com">#if defined(__cplusplus)</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="219"></td>
            <td class="FileContents-lineContents" id="219"><span class="pun">}</span><span class="pln">  </span><span class="com">// extern C</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="220"></td>
            <td class="FileContents-lineContents" id="220"><span class="com">#endif</span></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="221"></td>
            <td class="FileContents-lineContents" id="221"></td>
          </tr>
          <tr class="u-pre u-monospace FileContents-line">
            <td class="u-lineNum u-noSelect FileContents-lineNum" data-line-number="222"></td>
            <td class="FileContents-lineContents" id="222"><span class="com">#endif</span><span class="pln">  </span><span class="com">// OPENSSL_HEADER_MLKEM_H</span></td>
          </tr>
        </table>
        <script nonce="1UZkqVvwSNxd9gu1D2NFVg">
          for (let lineNumEl of document.querySelectorAll('td.u-lineNum')) {
            lineNumEl.onclick = () => {
              window.location.hash =
                  `#${lineNumEl.getAttribute('data-line-number')}`;
            };
          }
        </script>
      
      
    
    
  
      
      
    </div>
  </div>
  
    
      <footer class="Site-footer">
    <div class="Footer">
      <span class="Footer-poweredBy">Powered by <a href="https://gerrit.googlesource.com/gitiles/">Gitiles</a>| <a href="https://policies.google.com/privacy">Privacy</a>| <a href="https://policies.google.com/terms">Terms</a></span>
      <span class="Footer-formats"><a class="u-monospace Footer-formatsItem" href="?format=TEXT">txt</a> <a class="u-monospace Footer-formatsItem" href="?format=JSON">json</a></span>
    </div>
    
  </footer>
    
    
  

  
</body>
</html>
