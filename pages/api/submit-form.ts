import type { NextApiRequest, NextApiResponse } from 'next';

type ResponseData = {
  message: string;
  success: boolean;
  data?: any;
  error?: string;
};

export default async function handler(
  req: NextApiRequest,
  res: NextApiResponse<ResponseData>
) {
  if (req.method !== 'POST') {
    return res.status(405).json({
      message: 'Method not allowed',
      success: false
    });
  }

  try {
    const { name, email, phone, quizAnswers } = req.body;

    // Validate required fields
    if (!name || !email) {
      return res.status(400).json({
        message: 'Name and email are required',
        success: false
      });
    }

    // Determine IBS type based on quiz answers
    let ibsType = 'unknown';
    if (quizAnswers?.q1 === 'A') {
      ibsType = 'IBS-D';
    } else if (quizAnswers?.q1 === 'B') {
      ibsType = 'IBS-C';
    } else if (quizAnswers?.q1 === 'C') {
      ibsType = 'Stress-Type';
    } else if (quizAnswers?.q1 === 'D') {
      ibsType = 'Women-Type';
    }

    // Prepare payload for Zapier webhook
    const zapierPayload = {
      name,
      email,
      phone: phone || 'N/A',
      ibs_type: ibsType,
      quiz_answers: quizAnswers,
      submitted_at: new Date().toISOString(),
      source: 'reizdarmtest-local'
    };

    // Send to Zapier webhook (replace with your actual webhook URL)
    const zapierWebhookUrl = process.env.ZAPIER_WEBHOOK_URL;

    if (zapierWebhookUrl) {
      const zapierResponse = await fetch(zapierWebhookUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(zapierPayload)
      });

      if (!zapierResponse.ok) {
        console.error('Zapier webhook error:', zapierResponse.statusText);
      }
    } else {
      console.log('Zapier webhook URL not configured, logging payload:', zapierPayload);
    }

    // Return success response
    return res.status(200).json({
      message: 'Form submitted successfully',
      success: true,
      data: {
        ibs_type: ibsType
      }
    });

  } catch (error) {
    console.error('Form submission error:', error);
    return res.status(500).json({
      message: 'Internal server error',
      success: false,
      error: error instanceof Error ? error.message : 'Unknown error'
    });
  }
}
