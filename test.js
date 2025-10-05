// Test JavaScript file
import { useState } from 'react';

function greet(name) {
  return `Hello, ${name}!`;
}

class Person {
  constructor(name) {
    this.name = name;
  }

  sayHello() {
    return greet(this.name);
  }
}

export { greet, Person };