/**
 * @param {Function} fn
 * @return {Function}
 */
var once = function(fn) {
    let flag = false;
    let result;
    return function(...args){
        if(!flag)
        {
            result = fn(...args)
            flag = true;
            return result;
        }
        else
        {
            return undefined;
        }
    }
};


// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna