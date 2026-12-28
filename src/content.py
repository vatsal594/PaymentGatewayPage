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

# Bank transfer is shown on its own above the India table
FEATURE_IN = {'tag': 'Lowest fee', 'title': 'IMPS, RTGS or NEFT', 'text': 'Bank transfer to your own virtual account',
              'fee': '0.02%', 'fee_note': '+ 18% GST per transaction', 'link': 'See how it works'}
TABLE_IN_TITLE = 'Or pay online'

# name, detail, card logos, fees by column (one value = same for every column), names on statement
# A fee starting with "*" is the lowest in its column.
COLS_IN = ['Netbanking', 'Debit card', 'Credit card']
METHODS_IN = [
    ('PayU', 'Netbanking and cards', [], ['*1.95%', '*1.95%', '2.5%'], ['payu.in/resellerclub', 'Endurance International Group (India) Private Limited']),
    ('CCAvenue', 'Netbanking and cards', [], ['2%', '2%', '*2.2%'], ['www.ccavenue.com/resellerclub']),
    ('Pay.pw', 'Cards only', ['Visa', 'Mastercard', 'RuPay', 'American Express', 'Discover'], ['', '2.7% + ₹6', '2.7% + ₹6'], ['RAZ*ResellerClub.com']),
    ('PayPal', 'Only for clients outside India', [], ['6% + 25¢'], ['PAYPAL *EIGIndia']),
]
LEGEND_IN = 'Lowest online fee for that way of paying'
COLS_GL = ['Most countries', 'United States']
METHODS_GL = [
    ('Pay.pw', 'Debit or credit card', ['Visa', 'Mastercard', 'American Express', 'Discover'], ['2.7% + 10¢', '2.7% + 10¢'], ['EIG*ResellerClub']),
    ('PayPal', 'Debit card, credit card or PayPal balance', [], ['2.9% + 25¢', '1.9% + 25¢'], ['PAYPAL *PDR Solutions US LLC', 'PAYPAL NewFold ResellerClub (United States)']),
    ('WebMoney', 'Online wallet', [], ['2.15% + $0.035', '2.15% + $0.035'], []),
    ('Wire transfer', 'US dollars only', [], ['$15 per transfer', '$15 per transfer'], None),
]
LOCAL_GL = '<strong>Also available locally:</strong> Alipay (1.8% + $0.035) and UMPay (0.8%) in China, and Ebanx (2.75%) in Brazil.' + Q

BANK_IN = {
    'eyebrow': 'Bank transfer', 'title': 'Pay by IMPS, RTGS or NEFT.',
    'lead': 'Transfer straight to your own virtual account. You don’t need to raise a ticket or call billing to get a receipt.',
    'steps': [
        ('Get your account number', 'Find your virtual account number in your control panel.'),
        ('Add it as a payee', 'Save it as a payee or beneficiary in your banking app.'),
        ('Transfer the funds', 'IMPS is the faster option and works 24 hours a day, 365 days a year.'),
        ('Use your balance', 'NEFT and RTGS funds are credited once received, as per banking hours.'),
    ],
    'note': f'Need help with a transfer? <a href="{HELP}">Contact our billing team</a>.',
}
BANK_GL = {
    'eyebrow': 'Wire transfer', 'title': 'Pay by wire transfer.',
    'lead': 'Send US dollars from your bank to your ResellerClub balance.',
    'steps': [
        ('Get our bank details', f'<a href="{HELP}">Ask our billing team</a> for the account to pay into.' + Q),
        ('Send your wire', 'Pay in US dollars. A $15 wire transfer fee applies.'),
        ('Raise a billing ticket', f'<a href="{HELP}">Send us the transfer details</a> so we can match your payment.'),
        ('Use your balance', 'We confirm the transfer and credit your account within 5 working days.' + Q),
    ],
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
    ('Do I need to pay to create an account?', 'No. There is no activation or sign-up fee. You add funds when you are ready to start selling.'),
    ('Why was less added to my balance than I paid?', 'For card and PayPal payments, the transaction fee is deducted before the funds reach your balance.'),
    ('Do my funds expire?', 'No. Your funds have no time limit, and you can use all of them to buy any of our products and services.'),
    ('What happens if my balance runs out?', 'You can add any amount whenever you need to. If a customer orders while your balance is too low, the order stays in Pending Execution until you add the funds.'),
    ('What are Total Receipts?', 'Total Receipts is all the business you have done with us, plus your current deposit. It decides your pricing slab, so your prices get better as it grows. <a href="/pricing">See pricing</a>.'),
    ('What name will I see on my statement?', 'It depends on how you pay. Check “Name on your statement” in the <a href="#methods">fees table</a>.'),
    ('Who can I ask about payment or refund charges?', f'Raise a <a href="{HELP}">billing request</a> and our team will help.'),
]
CTA = {'eyebrow': 'Get started', 'title': 'Ready to start selling?', 'lead': 'Create your account, add funds when you are ready, and sell under your own brand.'}
LOGO_LINE = 'Pay with the methods you already use'
LOGOS_IN = ['Visa', 'Mastercard', 'RuPay', 'American Express', 'Discover', 'PayU', 'CCAvenue', 'PayPal']
LOGOS_GL = ['Visa', 'Mastercard', 'American Express', 'Discover', 'PayPal', 'WebMoney']
