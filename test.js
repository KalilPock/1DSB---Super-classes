// Simple test to verify the logic of the WhatsApp link generator
// Since we don't have a DOM in Node.js, we'll just test a standalone version of the function logic.

const assert = require('assert');

function generateWhatsAppLink(message) {
    const phoneNumber = '5541992169716';
    const encodedMessage = encodeURIComponent(message);
    return `https://wa.me/${phoneNumber}?text=${encodedMessage}`;
}

// Test Case 1: Standard message
const msg1 = "Vim do Google";
const url1 = generateWhatsAppLink(msg1);
assert.strictEqual(url1, "https://wa.me/5541992169716?text=Vim%20do%20Google");

// Test Case 2: Special characters
const msg2 = "Olá! Quero agendar.";
const url2 = generateWhatsAppLink(msg2);
// Expected encoding of space is %20 and ! is !, but encodeURIComponent might differ slightly depending on implementation,
// usually ! is not encoded by encodeURIComponent but spaces are.
// Actually '!' is not encoded by encodeURIComponent.
assert.ok(url2.includes("Ol%C3%A1"));

console.log("✅ WhatsApp Link Logic Test Passed");
