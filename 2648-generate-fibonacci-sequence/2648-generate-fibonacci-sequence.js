/**
 * @return {Generator<number>}
 */
var fibGenerator = function*() {
    let current = 0
    let next = 1
    while(true)
    {
        yield current;
        [current,next] = [next,current+next]
    }
};


/**
 * const gen = fibGenerator();
 * gen.next().value; // 0
 * gen.next().value; // 1
 */

// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna