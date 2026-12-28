"""Final page copy. Every fact comes from the old Payment Methods or Program FAQ pages
(see CONTENT-CHECK.md). Q marks a value Billing still has to confirm."""
Q = '<span class="pm-q">confirm</span>'
HELP = 'https://helpdesk.resellerclub.com/'

HERO = {
    'eyebrow': 'Payment methods',
    'title': 'Add funds <mark>your way.</mark>',
    'lead_in': 'Pay by card, netbanking or bank transfer.',
    'lead_gl': 'Pay by card, PayPal or wire transfer.',
    'lead': 'Then use your balance to buy any ResellerClub product, from domains and hosting to email and SSL.',
    'ticks': [('shield', 'No activation or sign-up fee'), ('undo', 'Unused funds are refundable')],
}

FEES_LEAD = 'Each method has its own transaction fee. For card and PayPal payments, the fee is deducted before the funds reach your balance.'

# Left card: bank transfer
FEATURE_IN = {'tag': 'Lowest fee', 'title': 'IMPS, RTGS or NEFT', 'fee': '0.02%', 'fee_note': 'per transaction (+ 18% GST)',
              'points': ['Pay into your own virtual account', 'No ticket needed for a receipt', 'IMPS works 24 hours a day, 365 days a year', 'Refunds go back to the same account'], 'link': 'See how it works'}
FEATURE_GL = {'tag': 'US dollars', 'title': 'Wire transfer', 'fee': '$15', 'fee_note': 'per transfer',
              'points': ['Pay in US dollars from your bank', 'Raise a billing ticket after you pay', 'We confirm it and credit your account within 5 working days' + Q], 'link': 'See how it works'}

# Right cards: name, [(way of paying, fee)], card logos, name on statement
METHODS_IN = [
    ('PayU', [('Netbanking', '1.95%'), ('Debit card', '1.95%'), ('Credit card', '2.5%')], [], 'payu.in/resellerclub, or Endurance International Group (India) Private Limited'),
    ('CCAvenue', [('Netbanking', '2%'), ('Debit card', '2%'), ('Credit card', '2.2%')], [], 'www.ccavenue.com/resellerclub'),
    ('Pay.pw', [('Debit card', '2.7% + ₹6'), ('Credit card', '2.7% + ₹6')], ['Visa', 'Mastercard', 'RuPay', 'American Express', 'Discover'], 'RAZ*ResellerClub.com'),
    ('PayPal', [('Clients outside India only', '6% + 25¢')], [], 'PAYPAL *EIGIndia'),
]
METHODS_GL = [
    ('Pay.pw', [('Debit card', '2.7% + 10¢'), ('Credit card', '2.7% + 10¢')], ['Visa', 'Mastercard', 'American Express', 'Discover'], 'EIG*ResellerClub'),
    ('PayPal', [('Most countries', '2.9% + 25¢'), ('United States', '1.9% + 25¢')], [], 'PAYPAL *PDR Solutions US LLC, or PAYPAL NewFoldResellerClub in the United States'),
    ('WebMoney', [('Online wallet', '2.15% + $0.035')], [], ''),
    ('Local options', [('Alipay, China', '1.8% + $0.035'), ('UMPay, China', '0.8%'), ('Ebanx, Brazil', '2.75%')], [], ''),
]

# ---- Table view of the same fees (review bar: Table). If a fee changes, update the cards above AND this table. ----
# icon, name, detail, [(fee, note)], name on statement, tag
TABLE_IN = [
    ('bank', 'IMPS, RTGS or NEFT', 'Bank transfer to your own virtual account', [('0.02%', '+ 18% GST')], '', 'Lowest fee'),
    ('card', 'PayU', 'Netbanking, debit card or credit card', [('1.95%', 'netbanking or debit card'), ('2.5%', 'credit card')], 'Endurance International Group (India) Private Limited, or payu.in/resellerclub', ''),
    ('card', 'CCAvenue', 'Netbanking, debit card or credit card', [('2%', 'netbanking or debit card'), ('2.2%', 'credit card')], 'www.ccavenue.com/resellerclub', ''),
    ('card', 'Pay.pw', 'Visa, Mastercard, RuPay, American Express or Discover', [('2.7% + ₹6', 'debit or credit card')], 'RAZ*ResellerClub.com', ''),
    ('wallet', 'PayPal', 'Only for clients outside India', [('6% + 25¢', '')], 'PAYPAL *EIGIndia', ''),
]
TABLE_GL = [
    ('card', 'Pay.pw', 'Visa, Mastercard, American Express or Discover', [('2.7% + 10¢', 'debit or credit card')], 'EIG*ResellerClub', ''),
    ('wallet', 'PayPal', 'Debit card, credit card or PayPal balance', [('2.9% + 25¢', 'most countries'), ('1.9% + 25¢', 'United States')], 'PAYPAL *PDR Solutions US LLC, or PAYPAL NewFoldResellerClub in the United States', ''),
    ('globe', 'WebMoney', 'Online wallet', [('2.15% + $0.035', '')], '', ''),
    ('bank', 'Wire transfer', 'US dollars only', [('$15', 'per transfer')], '', ''),
]
LOCAL_GL = '<strong>Also available locally:</strong> Alipay (1.8% + $0.035) and UMPay (0.8%) in China, and Ebanx (2.75%) in Brazil.' + Q

BANK_IN = {
    'eyebrow': 'Bank transfer', 'title': 'Pay by IMPS, RTGS or NEFT.',
    'lead': 'Transfer straight to your own virtual account. You don’t need to raise a ticket or call billing to get a receipt.',
    'steps': [
        ('hash', 'Get your account number', 'Find your virtual account number in your control panel.'),
        ('payee', 'Add it as a payee', 'Save it as a payee or beneficiary in your banking app.'),
        ('send', 'Transfer the funds', 'IMPS is the faster option and works 24 hours a day, 365 days a year.'),
        ('wallet', 'Use your balance', 'NEFT and RTGS funds are credited once received, as per banking hours.'),
    ],
    'help': ('Need help with a transfer?', 'Connect with our billing team to know more.', 'Contact billing team'),
}
BANK_GL = {
    'eyebrow': 'Wire transfer', 'title': 'Pay by wire transfer.',
    'lead': 'Send US dollars from your bank to your ResellerClub balance.',
    'steps': [
        ('bank', 'Get our bank details', f'<a href="{HELP}">Ask our billing team</a> for the account to pay into.' + Q),
        ('send', 'Send your wire', 'Pay in US dollars. A $15 wire transfer fee applies.' + Q),
        ('ticket', 'Raise a billing ticket', f'<a href="{HELP}">Send us the transfer details</a> so we can match your payment.'),
        ('wallet', 'Use your balance', 'We confirm the transfer and credit your account within 5 working days.' + Q),
    ],
    'help': ('Need help with a wire transfer?', 'Our billing team can share the bank details and answer your questions.', 'Contact billing team'),
    'list_title': 'What to include in your ticket',
    'list': ['Reseller username', 'Company name', 'Date of transfer', 'Originating bank', 'Amount transferred', 'Your bank account number'],
}

WITHDRAW = {
    'eyebrow': 'Withdraw funds', 'title': 'Changed your mind? Get your unused funds back.',
    'lead': 'We refund any unused part of your deposit within 14 days of your request.',
    'steps': [
        ('Talk to us first', 'In your control panel, go to <b>Help &gt; Contact Account Manager</b> and tell us what went wrong.'),
        ('Place your request', 'Still want a refund? Go to <b>My Billing &gt; Withdraw Funds</b> and follow the steps.'),
        ('Get your refund', 'We pay it back the same way you paid. <span class="only-in">Bank transfers go back to the same account.</span>'),
    ],
    'note_title': 'Before you withdraw',
    'note': ['The amount may change slightly because of exchange rates or payment gateway charges.',
             'We may put your account on hold if the refund takes your Total Receipts below the minimum activation amount.'],
}

FAQ = [
    ('Do I need to pay to create an account?', 'No. There is no activation or sign-up fee. To start selling, you make a first deposit, and you can use all of it to buy our products. <a href="/pricing">See pricing</a>.'),
    ('Why was less added to my balance than I paid?', 'For card and PayPal payments, the transaction fee is deducted before the funds reach your balance.'),
    ('Do my funds expire?', 'No. Your funds have no time limit, and you can use all of them to buy any of our products and services.'),
    ('What happens if my balance runs out?', 'You can add any amount whenever you need to. If a customer orders while your balance is too low, the order stays in Pending Execution until you add the funds.'),
    ('What are Total Receipts?', 'Total Receipts is all the business you have done with us, plus your current deposit. It decides your pricing slab, so your prices get better as it grows. <a href="/pricing">See pricing</a>.'),
    ('What name will I see on my statement?', 'It depends on how you pay. Look for the statement name listed with your <a href="#methods">payment method</a>.'),
    ('Who can I ask about payment or refund charges?', f'Raise a <a href="{HELP}">billing request</a> and our team will help.'),
]
CTA = {'eyebrow': 'Get started', 'title': 'Ready to start selling?', 'lead': 'Create your account, add funds when you are ready, and sell under your own brand.'}
LOGO_LINE = 'Pay with the methods you already use'
LOGOS_IN = ['Visa', 'Mastercard', 'RuPay', 'American Express', 'Discover', 'PayU', 'CCAvenue', 'PayPal']
LOGOS_GL = ['Visa', 'Mastercard', 'American Express', 'Discover', 'PayPal', 'WebMoney']
