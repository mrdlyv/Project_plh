const fs = require('fs');

const cp1252_to_byte = {
    '€': 0x80, '‚': 0x82, 'ƒ': 0x83, '„': 0x84, '…': 0x85, '†': 0x86, '‡': 0x87,
    'ˆ': 0x88, '‰': 0x89, 'Š': 0x8A, '‹': 0x8B, 'Œ': 0x8C, 'Ž': 0x8E,
    '‘': 0x91, '’': 0x92, '“': 0x93, '”': 0x94, '•': 0x95, '–': 0x96, '—': 0x97,
    '˜': 0x98, '™': 0x99, 'š': 0x9A, '›': 0x9B, 'œ': 0x9C, 'ž': 0x9E, 'Ÿ': 0x9F
};

function mojibakeToUtf8(str) {
    let bytes = [];
    for (let i = 0; i < str.length; i++) {
        let char = str[i];
        let code = char.charCodeAt(0);
        // If standard CP1252 mapping for 0-255 where ISO-8859-1 matches unicode
        if (code <= 0x7F || (code >= 0xA0 && code <= 0xFF)) {
            bytes.push(code);
        } else if (cp1252_to_byte[char] !== undefined) {
            bytes.push(cp1252_to_byte[char]);
        } else {
            // fallback
            bytes.push(code & 0xFF);
        }
    }
    return Buffer.from(bytes).toString('utf8');
}

const files = [
    'c:\\Users\\Lenovo\\Desktop\\Project PLH\\Project\\index\\index.html',
    'c:\\Users\\Lenovo\\Desktop\\Project PLH\\Project\\about\\about.html'
];

for (let file of files) {
    let content = fs.readFileSync(file, 'utf8');
    if (content.indexOf('XidmÉ™t') !== -1 || content.indexOf('mÃ¼raciÉ™t') !== -1) {
        let fixed = mojibakeToUtf8(content);
        // Also inject the proper text color fixes if they weren't fully correct
        fixed = fixed.replace(
            "id=\"serviceModalTitle\" class=\"fw-bold tracking-tight text-white\"",
            "id=\"serviceModalTitle\" class=\"fw-bold tracking-tight text-white\""
        );
        fixed = fixed.replace(
            "id=\"serviceModalTitle\" class=\"fw-bold tracking-tight\"",
            "id=\"serviceModalTitle\" class=\"fw-bold tracking-tight text-white\""
        );

        fixed = fixed.replace(
            "class=\"bi bi-file-earmark-text fs-4 text-dark\"",
            "class=\"bi bi-file-earmark-text fs-4 text-white\""
        );

        fixed = fixed.replace(
            "className = 'bi ' + icon + ' fs-4 text-white'",
            "className = 'bi ' + icon + ' fs-4 text-dark'"
        );

        fs.writeFileSync(file, fixed, 'utf8');
        console.log('Fixed ' + file);
    } else {
        console.log('No mojibake found in ' + file);
    }
}
