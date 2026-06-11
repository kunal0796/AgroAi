const express = require("express");
const router = express.Router();
const nodemailer = require("nodemailer");

router.post("/", async (req, res) => {
  console.log("📧 CONTACT API CALLED");

  const { name, email, phone, farmSize, interests, message } = req.body;

  // Validate required fields
  if (!name || !email || !message) {
    return res.status(400).json({ 
      success: false, 
      error: "Name, email, and message are required." 
    });
  }

  // Build professional HTML email
  const interestsList = interests && interests.length > 0 
    ? interests.map(t => `<span style="display:inline-block;background:#e8f5e9;color:#2e7d32;padding:4px 12px;border-radius:20px;font-size:13px;margin:2px 4px;">${t}</span>`).join("")
    : '<span style="color:#999;">Not specified</span>';

  const htmlBody = `
    <div style="font-family:'Segoe UI',Roboto,Arial,sans-serif;max-width:600px;margin:0 auto;background:#ffffff;border-radius:16px;overflow:hidden;box-shadow:0 4px 24px rgba(0,0,0,0.08);">
      
      <!-- Header -->
      <div style="background:linear-gradient(135deg,#1a472a,#0d2818);padding:32px 36px;text-align:center;">
        <h1 style="color:#4ade80;margin:0;font-size:22px;letter-spacing:1px;">🌾 AgroAI</h1>
        <p style="color:rgba(255,255,255,0.6);margin:8px 0 0;font-size:13px;">New Consultation Request</p>
      </div>

      <!-- Body -->
      <div style="padding:32px 36px;">
        
        <div style="background:#f8fdf9;border-left:4px solid #4ade80;border-radius:0 12px 12px 0;padding:20px 24px;margin-bottom:24px;">
          <h2 style="color:#1a472a;margin:0 0 4px;font-size:18px;">📋 New Lead from Website</h2>
          <p style="color:#666;margin:0;font-size:13px;">Submitted on ${new Date().toLocaleString("en-IN", { timeZone: "Asia/Kolkata", dateStyle: "full", timeStyle: "short" })}</p>
        </div>

        <!-- Contact Details -->
        <table style="width:100%;border-collapse:collapse;margin-bottom:24px;">
          <tr style="border-bottom:1px solid #f0f0f0;">
            <td style="padding:14px 0;color:#888;font-size:13px;width:130px;vertical-align:top;">👤 Full Name</td>
            <td style="padding:14px 0;color:#1a1a1a;font-size:15px;font-weight:600;">${name}</td>
          </tr>
          <tr style="border-bottom:1px solid #f0f0f0;">
            <td style="padding:14px 0;color:#888;font-size:13px;vertical-align:top;">📧 Email</td>
            <td style="padding:14px 0;color:#1a1a1a;font-size:15px;"><a href="mailto:${email}" style="color:#2e7d32;text-decoration:none;">${email}</a></td>
          </tr>
          <tr style="border-bottom:1px solid #f0f0f0;">
            <td style="padding:14px 0;color:#888;font-size:13px;vertical-align:top;">📞 Phone</td>
            <td style="padding:14px 0;color:#1a1a1a;font-size:15px;">${phone || '<span style="color:#ccc;">Not provided</span>'}</td>
          </tr>
          <tr style="border-bottom:1px solid #f0f0f0;">
            <td style="padding:14px 0;color:#888;font-size:13px;vertical-align:top;">🌾 Farm Size</td>
            <td style="padding:14px 0;color:#1a1a1a;font-size:15px;">${farmSize ? farmSize + " acres" : '<span style="color:#ccc;">Not provided</span>'}</td>
          </tr>
          <tr style="border-bottom:1px solid #f0f0f0;">
            <td style="padding:14px 0;color:#888;font-size:13px;vertical-align:top;">🏷️ Interests</td>
            <td style="padding:14px 0;">${interestsList}</td>
          </tr>
        </table>

        <!-- Message -->
        <div style="background:#f9f9f9;border-radius:12px;padding:20px 24px;margin-bottom:24px;">
          <h3 style="color:#1a472a;margin:0 0 10px;font-size:14px;">💬 Message</h3>
          <p style="color:#333;font-size:15px;line-height:1.7;margin:0;white-space:pre-wrap;">${message}</p>
        </div>

        <!-- Quick Actions -->
        <div style="text-align:center;margin-top:28px;">
          <a href="mailto:${email}" style="display:inline-block;background:linear-gradient(135deg,#4ade80,#22d3ee);color:#000;text-decoration:none;padding:12px 32px;border-radius:30px;font-weight:700;font-size:14px;margin:0 8px;">↩️ Reply to ${name}</a>
          ${phone ? `<a href="https://wa.me/${phone.replace(/[^0-9]/g, "")}" style="display:inline-block;background:#25D366;color:#fff;text-decoration:none;padding:12px 32px;border-radius:30px;font-weight:700;font-size:14px;margin:0 8px;">💬 WhatsApp</a>` : ""}
        </div>
      </div>

      <!-- Footer -->
      <div style="background:#f8f8f8;padding:20px 36px;text-align:center;border-top:1px solid #eee;">
        <p style="color:#aaa;font-size:12px;margin:0;">🌾 AgroAI — Precision Farming Intelligence</p>
        <p style="color:#ccc;font-size:11px;margin:4px 0 0;">This email was sent from the AgroAI website contact form.</p>
      </div>
    </div>
  `;

  // Plain text fallback
  const textBody = `
AgroAI — New Consultation Request
==================================

Name: ${name}
Email: ${email}
Phone: ${phone || "Not provided"}
Farm Size: ${farmSize ? farmSize + " acres" : "Not provided"}
Interests: ${interests && interests.length > 0 ? interests.join(", ") : "Not specified"}

Message:
${message}

==================================
Sent from AgroAI Contact Form
  `.trim();

  try {
    // Create transporter using Gmail SMTP
    const transporter = nodemailer.createTransport({
      service: "gmail",
      auth: {
        user: process.env.GMAIL_USER,
        pass: process.env.GMAIL_APP_PASSWORD,
      },
    });

    // Send the email
    await transporter.sendMail({
      from: `"AgroAI Contact Form" <${process.env.GMAIL_USER}>`,
      to: process.env.GMAIL_USER,
      replyTo: email,
      subject: `🌾 AgroAI Consultation — ${name}`,
      text: textBody,
      html: htmlBody,
    });

    console.log("✅ Email sent successfully to", process.env.GMAIL_USER);
    res.json({ success: true, message: "Message sent successfully!" });

  } catch (err) {
    console.error("❌ Email send error:", err);
    res.status(500).json({ 
      success: false, 
      error: "Failed to send message. Please try again or contact us via WhatsApp." 
    });
  }
});

module.exports = router;
