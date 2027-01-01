Fix this issue in the main `throttle`. The Lodash-compatible one already matches Lodash. Leave the changes uncommitted.

Dependencies are not installed. `bun test src/function src/compat/function` runs the specs.

# Timing of calls from `throttle` not as expected.

Part of the description of `throttle` states:
> Unlike `debounce`, throttle ensures the function is executed at least once during the specified time period.

The actual implementation does *not* ensure this. (... it's useful as-is, but the actual behavior seems difficult to describe...)

The "Lodash compatible" variant does not make promises regarding timing beyond "at most once per specified time interval". This is similar to what Lodash itself promises. There is, however, a promise of 100% compatibility with Lodash for `es-toolkit/compat`, and they don't actually behave the same.

I made a test-script to compare the behavior of es-toolkit to Lodash and Underscore.js:

```typescript
#!/usr/bin/env -S yarn tsx

import toolkitCompat from "es-toolkit/compat";
import * as toolkit from "es-toolkit";
import lodash from "lodash";
import underscore from "underscore";

function delay(ms: number): Promise<void> {
  return new Promise((resolve, _reject) => {
    setTimeout(() => {
      resolve();
    }, ms);
  });
}

function logTimes(start: number, invoked: number): void {
  console.log({
    throttled: invoked - start,
    actual: Date.now() - start,
  });
}

const throttleMs = 50;

async function test(
  label: string,
  throttled: (throttledInvoked: number) => void,
): Promise<void> {
  console.log("");
  console.log(label);
  throttled(Date.now());
  setTimeout(() => {
    throttled(Date.now());
  }, 20);
  setTimeout(() => {
    throttled(Date.now());
  }, 40);
  setTimeout(() => {
    throttled(Date.now());
  }, 60);
  setTimeout(() => {
    throttled(Date.now());
  }, 80);

  setTimeout(() => {
    throttled(Date.now());
  }, 300);
  setTimeout(() => {
    throttled(Date.now());
  }, 320);

  await delay(400);
}

async function main() {
  await test(
    "Underscore.js",
    underscore.throttle(logTimes.bind(null, Date.now()), throttleMs),
  );
  await test(
    "Lodash",
    lodash.throttle(logTimes.bind(null, Date.now()), throttleMs),
  );
  await test(
    "es-toolkit -- Lodash compatibility",
    toolkitCompat.throttle(logTimes.bind(null, Date.now()), throttleMs),
  );
  await test(
    "es-toolkit",
    toolkit.throttle(logTimes.bind(null, Date.now()), throttleMs),
  );
}

main();

```

I set up functions throttled to 50 ms, and log when the throttled function was called as well as when the underlying function was called. The throttled function is called first in a burst every 20 ms, at 0, 20, 40, 60 and 80 ms, then later at 300 and 320 ms.

All of the throttle variants are called with default options, meaning leading and trailing calls enabled.

On my computer, with es-toolkit 1.44.0, lodash 4.17.23, underscore 1.13.7, a sample run gives:

```
Underscore.js
{ throttled: 0, actual: 1 }
{ throttled: 41, actual: 51 }
{ throttled: 81, actual: 101 }
{ throttled: 301, actual: 301 }
{ throttled: 321, actual: 351 }

Lodash
{ throttled: 0, actual: 0 }
{ throttled: 40, actual: 50 }
{ throttled: 80, actual: 110 }
{ throttled: 300, actual: 300 }
{ throttled: 320, actual: 351 }

es-toolkit -- Lodash compatibility
{ throttled: 0, actual: 1 }
{ throttled: 81, actual: 81 }
{ throttled: 301, actual: 301 }
{ throttled: 321, actual: 371 }

es-toolkit
{ throttled: 1, actual: 1 }
{ throttled: 62, actual: 62 }
{ throttled: 81, actual: 132 }
{ throttled: 301, actual: 301 }
{ throttled: 321, actual: 371 }
```

I assume that the offsets of one or two milliseconds are from overhead from running the code in Node.js in general, and not relevant wrt. comparison of throttle implementations.

The behavior of Underscore.js is entirely straightforward, the underlying function is called at the specified rate.

es-toolkit seems to have some preference for waiting a bit and performing a later call "immediately", which seems reasonable, though it is arguably in conflict with the documentation.

Lodash does something more complicated after the second call to the underlying function, and I'm not convinced that it's intentional.

The "Lodash compatible" throttle from es-toolkit does something else again. It doesn't behave like es-toolkit, which a naive implementation just translating the `options` parameter format might do, but it *also* doesn't behave like Lodash. ... in fact, the timings of the es-toolkit `throttle` which does *not* attempt to behave like Lodash behaves closer to Lodash?
