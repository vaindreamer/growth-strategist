# LUTS Happy Holidays email — sections

Paste each block into its own Custom HTML element in GHL, in this order. Set the preheader in GHL's email settings: "Warm wishes from all of us in Cebu, plus the VA team ready to support your 2027 operations."



## 01-top-bar

```html
<!-- LUTS Holiday Email | 01-top-bar -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;border-radius:10px 10px 0 0;overflow:hidden;">
  <tr><td style="background:#0B1E5A;padding:18px 32px;" class="px">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
      <td style="font-family:'Poppins',Arial,Helvetica,sans-serif;font-size:18px;font-weight:900;color:#FFFFFF;letter-spacing:1px;">
        <span style="color:#FFB800;">&#11041;</span> LEVEL <span style="color:#FFB800;">UP</span>
        <div style="font-family:'Poppins',Arial,Helvetica,sans-serif;font-size:9px;font-weight:bold;letter-spacing:3px;color:#9FB6E8;margin-top:2px;">TALENT SOLUTIONS</div>
      </td>
      <td align="right" style="font-size:12px;color:#FFB800;font-weight:bold;letter-spacing:2px;">HAPPY HOLIDAYS</td>
    </tr></table>
  </td></tr>
</table>
```

## 02-hero-headline

```html
<!-- LUTS Holiday Email | 02-hero-headline -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td align="center" style="background:#004AAD;padding:36px 32px 28px;" class="px">
    <div style="font-size:13px;letter-spacing:4px;color:#FFB800;font-weight:bold;">&#10022; SEASON'S GREETINGS FROM CEBU &#10022;</div>
    <div class="h1" style="font-family:'Poppins',Arial,Helvetica,sans-serif;font-size:36px;line-height:42px;font-weight:900;color:#FFFFFF;margin-top:12px;">
      Happy Holidays,<br><span style="color:#FFB800;">{{contact.first_name}}!</span>
    </div>
    <div style="font-size:16px;line-height:24px;color:#DCE6FA;margin-top:12px;">
      Thank you for being part of our 2026.<br>Here's to leveling up together in 2027.
    </div>
  </td></tr>
</table>
```

## 03-hero-photo

```html
<!-- LUTS Holiday Email | 03-hero-photo -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td style="background:#004AAD;padding:0 32px 32px;" class="px">
    <img src="team-photo.jpg" width="536" alt="The Level Up Talent Solutions team in Cebu" style="display:block;width:100%;max-width:536px;height:auto;border-radius:8px;border:3px solid #FFB800;">
  </td></tr>
</table>
```

## 04-letter

```html
<!-- LUTS Holiday Email | 04-letter -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td style="padding:36px 40px 8px;" class="px">
    <p style="margin:0 0 16px;font-size:16px;line-height:26px;color:#1F2A44;">Hi {{contact.first_name}},</p>
    <p style="margin:0 0 16px;font-size:16px;line-height:26px;color:#1F2A44;">
      From all of us at Level Up, <strong>Maligayang Pasko</strong> &mdash; Merry Christmas and happy holidays to you and your team!
    </p>
    <p style="margin:0 0 16px;font-size:16px;line-height:26px;color:#1F2A44;">
      This year we've watched business owners hand off the tasks that were holding them back and get hours of their week back. We're grateful for every conversation, every partnership and every win we shared along the way.
    </p>
    <p style="margin:0;font-size:16px;line-height:26px;color:#1F2A44;">
      As you map out 2027, we want you to know one thing: <strong style="color:#004AAD;">your support team is already here and ready.</strong>
    </p>
  </td></tr>
</table>
```

## 05-section-heading

```html
<!-- LUTS Holiday Email | 05-section-heading -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td align="center" style="padding:32px 40px 6px;" class="px">
    <div style="font-size:12px;letter-spacing:3px;color:#0099FF;font-weight:bold;">MEET YOUR 2027 SUPPORT TEAM</div>
    <div style="font-family:'Poppins',Arial,Helvetica,sans-serif;font-size:24px;line-height:30px;font-weight:900;color:#0B1E5A;margin-top:8px;">
      Virtual Assistants Ready to Start in January
    </div>
    <div style="width:60px;height:4px;background:#FFB800;margin:14px auto 0;line-height:4px;font-size:0;">&nbsp;</div>
  </td></tr>
</table>
```

## 06-va-cards

```html
<!-- LUTS Holiday Email | 06-va-cards -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <!-- VA cards: 3 featured services -->
  <tr><td style="padding:20px 28px 8px;" class="px">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
      <tr>
        <td class="col" width="33%" valign="top" style="background:#EFF6FD;padding:24px 18px 26px;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" valign="middle" width="44" height="44" style="width:44px;height:44px;background:#1E47AE;border-radius:12px;font-size:22px;line-height:44px;">&#128203;</td>
          </tr></table>
          <div style="font-size:17px;line-height:23px;font-weight:700;color:#2B2E36;margin-top:22px;">Lean-Pro Admin VA</div>
          <div style="font-size:14px;line-height:21px;color:#1F2A44;margin-top:10px;margin-bottom:6px;">Our Admin Assistant VAs are here to help you stay organized and efficient.</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Email &amp; Calendar Management</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Client Communications</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Data Entry &amp; Document Management</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Travel &amp; Appointment Coordination</div>
          <div style="margin-top:16px;"><a href="https://lvluptalentsolutions.com/va-services-9860" target="_blank" style="font-size:13px;font-weight:700;color:#004AAD;text-decoration:none;">Learn more &rarr;</a></div>
        </td>
        <td class="col" width="33%" valign="top" style="background:#FCF5E0;padding:24px 18px 26px;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" valign="middle" width="44" height="44" style="width:44px;height:44px;background:#F4B63E;border-radius:12px;font-size:22px;line-height:44px;">&#128187;</td>
          </tr></table>
          <div style="font-size:17px;line-height:23px;font-weight:700;color:#2B2E36;margin-top:22px;">Lean-Pro Tech VA</div>
          <div style="font-size:14px;line-height:21px;color:#1F2A44;margin-top:10px;margin-bottom:6px;">Our Tech VAs are experts in streamlining your online systems, ensuring everything runs seamlessly behind the scenes.</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#B07D00;font-weight:700;">&#10003;</span>&nbsp; Software Integration &amp; Automation</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#B07D00;font-weight:700;">&#10003;</span>&nbsp; Tech Support</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#B07D00;font-weight:700;">&#10003;</span>&nbsp; Social Media Management</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#B07D00;font-weight:700;">&#10003;</span>&nbsp; Financial Management</div>
          <div style="margin-top:16px;"><a href="https://lvluptalentsolutions.com/va-services-9860" target="_blank" style="font-size:13px;font-weight:700;color:#004AAD;text-decoration:none;">Learn more &rarr;</a></div>
        </td>
        <td class="col" width="33%" valign="top" style="background:#EFF6FD;padding:24px 18px 26px;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" valign="middle" width="44" height="44" style="width:44px;height:44px;background:#1E47AE;border-radius:12px;font-size:22px;line-height:44px;">&#128202;</td>
          </tr></table>
          <div style="font-size:17px;line-height:23px;font-weight:700;color:#2B2E36;margin-top:22px;">Lean-Pro Business Manager VA</div>
          <div style="font-size:14px;line-height:21px;color:#1F2A44;margin-top:10px;margin-bottom:6px;">A Business Manager VA acts as your right-hand person, handling high-level strategy and operations.</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Project Management</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Operations &amp; Process Optimization</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Strategic Planning &amp; Growth</div>
          <div style="font-size:13px;line-height:19px;color:#1F2A44;margin-top:7px;"><span style="color:#004AAD;font-weight:700;">&#10003;</span>&nbsp; Website Management</div>
          <div style="margin-top:16px;"><a href="https://lvluptalentsolutions.com/va-services-9860" target="_blank" style="font-size:13px;font-weight:700;color:#004AAD;text-decoration:none;">Learn more &rarr;</a></div>
        </td>
      </tr>
    </table>
  </td></tr>
</table>
```

## 07-why-luts-strip

```html
<!-- LUTS Holiday Email | 07-why-luts-strip -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td style="padding:18px 34px 8px;" class="px">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#0B1E5A;border-radius:8px;">
      <tr>
        <td class="col" width="33%" align="center" style="padding:18px 10px;">
          <div style="font-size:22px;color:#FFB800;">&#11042;</div>
          <div style="font-size:13px;font-weight:bold;color:#FFFFFF;margin-top:4px;">Lean Six Sigma-trained</div>
        </td>
        <td class="col" width="34%" align="center" style="padding:18px 10px;">
          <div style="font-size:22px;color:#FFB800;">&#11042;</div>
          <div style="font-size:13px;font-weight:bold;color:#FFFFFF;margin-top:4px;">Hand-picked talent from Cebu</div>
        </td>
        <td class="col" width="33%" align="center" style="padding:18px 10px;">
          <div style="font-size:22px;color:#FFB800;">&#11042;</div>
          <div style="font-size:13px;font-weight:bold;color:#FFFFFF;margin-top:4px;">Ongoing monthly coaching</div>
        </td>
      </tr>
    </table>
  </td></tr>
</table>
```

## 08-holiday-offer

```html
<!-- LUTS Holiday Email | 08-holiday-offer -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td style="padding:28px 34px 8px;" class="px">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FFF6DC;border:2px dashed #FFB800;border-radius:10px;">
      <tr><td align="center" style="padding:28px 24px;">
        <div style="font-size:12px;letter-spacing:3px;color:#B07D00;font-weight:bold;">&#127873; OUR HOLIDAY GIFT TO YOU</div>
        <div style="font-family:'Poppins',Arial,Helvetica,sans-serif;font-size:24px;line-height:30px;font-weight:900;color:#0B1E5A;margin-top:8px;">
          Start 2027 with a <span style="color:#004AAD;">1-Week Free VA Trial</span>
        </div>
        <div style="font-size:15px;line-height:23px;color:#4A5570;margin-top:10px;">
          See how a Level Up VA fits into your workflow before you commit.<br>Book a quick planning call and we'll match you with the right assistant.
        </div>
        <table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:20px;"><tr>
          <td align="center" style="background:#004AAD;border-radius:6px;">
            <a href="BOOKING_LINK" target="_blank" style="display:inline-block;padding:15px 32px;font-family:'Poppins',Arial,Helvetica,sans-serif;font-size:16px;font-weight:bold;color:#FFFFFF;text-decoration:none;">Claim My Free Trial Week &rarr;</a>
          </td>
        </tr></table>
      </td></tr>
    </table>
  </td></tr>
</table>
```

## 09-sign-off

```html
<!-- LUTS Holiday Email | 09-sign-off -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td style="padding:30px 40px 10px;" class="px">
    <p style="margin:0 0 16px;font-size:16px;line-height:26px;color:#1F2A44;">
      Wishing you a restful holiday season and a strong start to the new year. When you're ready to plan 2027, we'll be here.
    </p>
    <p style="margin:0;font-size:16px;line-height:24px;color:#1F2A44;">
      Warmly,<br>
      <strong style="color:#0B1E5A;">Dr. Pedro T. Fernan III</strong><br>
      <span style="font-size:14px;color:#4A5570;">Founder &amp; CEO, and the whole Level Up team</span>
    </p>
  </td></tr>
</table>
```

## 10-holiday-schedule

```html
<!-- LUTS Holiday Email | 10-holiday-schedule -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;">
  <tr><td style="padding:20px 40px 32px;" class="px">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #E1E7F2;">
      <tr><td style="padding-top:16px;font-size:13px;line-height:20px;color:#6B7590;">
        <strong style="color:#0B1E5A;">&#128197; Holiday schedule:</strong> Our office will be closed [Dec XX] and [Jan X]. For anything urgent, just reply to this email and our team will get back to you.
      </td></tr>
    </table>
  </td></tr>
</table>
```

## 11-footer

```html
<!-- LUTS Holiday Email | 11-footer -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap');
  @media only screen and (max-width:620px){
    .container{width:100% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .col{display:block !important;width:100% !important;}
    .card{margin-bottom:12px !important;}
    .h1{font-size:30px !important;line-height:36px !important;}
  }
</style>
<table role="presentation" class="container" width="100%" align="center" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;margin:0 auto;background:#FFFFFF;font-family:'Poppins',Arial,Helvetica,sans-serif;border-radius:0 0 10px 10px;overflow:hidden;">
  <tr><td align="center" style="background:#0B1E5A;padding:24px 32px;" class="px">
    <div style="font-size:13px;color:#FFFFFF;font-weight:bold;">Level Up Talent Solutions</div>
    <div style="font-size:12px;line-height:19px;color:#9FB6E8;margin-top:6px;">
      Cebu, Philippines &nbsp;|&nbsp; <a href="https://lvluptalentsolutions.com" style="color:#FFB800;text-decoration:none;">lvluptalentsolutions.com</a>
    </div>
    <div style="font-size:11px;line-height:17px;color:#7F93C4;margin-top:12px;">
      You're receiving this because you've connected with Level Up Talent Solutions.<br>
      <a href="{{unsubscribe_link}}" style="color:#7F93C4;text-decoration:underline;">Unsubscribe</a>
    </div>
  </td></tr>
</table>
```
