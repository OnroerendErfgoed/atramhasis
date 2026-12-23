// Foundation JavaScript (still jQuery based, used for top-bar and tabs).
// Documentation can be found at: https://foundation.zurb.com/docs
if (window.jQuery && window.jQuery.fn.foundation) {
  window.jQuery(document).foundation();
}

var SAFE_PATH = /^\/[A-Za-z0-9\-._~%/]*$/;

/**
 * Resolve a (relative) url to an absolute url on the current origin.
 * Returns null for anything that is not a plain same-origin http(s) path,
 * so values read from the DOM can never become a javascript: or external url.
 */
function toSameOriginUrl(value) {
  if (!value) {
    return null;
  }
  var parsedUrl;
  try {
    parsedUrl = new URL(value, window.location.origin);
  } catch {
    return null;
  }
  if (
    (parsedUrl.protocol !== 'http:' && parsedUrl.protocol !== 'https:') ||
    parsedUrl.origin !== window.location.origin ||
    !SAFE_PATH.test(parsedUrl.pathname)
  ) {
    return null;
  }
  return window.location.origin + parsedUrl.pathname;
}

function setSchemeUrls(baseurl) {
  var form = document.getElementById('search-form');
  if (!form) {
    return;
  }
  var action = toSameOriginUrl(baseurl);
  if (action) {
    form.setAttribute('action', action);
  } else {
    form.removeAttribute('action');
  }
}

// eslint-disable-next-line @typescript-eslint/no-unused-vars
function getUrlVar(key) {
  return new URLSearchParams(window.location.search).get(key) || '';
}

function initApp() {
  // Set form action for label search form, on startup and value change.
  var scheme = document.getElementById('scheme');
  if (scheme) {
    setSchemeUrls(scheme.value);
    scheme.addEventListener('change', function () {
      setSchemeUrls(scheme.value);
    });
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initApp);
} else {
  initApp();
}
