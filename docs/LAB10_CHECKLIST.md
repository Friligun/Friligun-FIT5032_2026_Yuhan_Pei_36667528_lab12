# FIT5032 Lab 10 Checklist

## Requirements found in the lab brief

- [x] Install `axios` for HTTP requests.
- [x] Add a weather page and route named `WeatherCheck`.
- [x] Add a `Get Weather` navigation link.
- [x] Add a city search field bound to `city` and a `Search` action.
- [x] Display city, country, temperature in Celsius, description, and a weather icon.
- [x] Support a configured OpenWeatherMap API key through `VITE_OPENWEATHER_API_KEY`.
- [x] Provide a no-key Open-Meteo fallback so the demonstrated page remains runnable.
- [x] Add a `CountBookAPI` page and route.
- [x] Add a `Count Book API` navigation link.
- [x] Add a `GetAllBookAPI` route alias for the distinction-level wording.
- [x] Load `authors.json` with axios and return author count, total book count, and full JSON data.
- [x] Add loading, error, and refresh states to both API pages.
- [x] Capture browser evidence for Clayton, AU weather and the JSON response.
- [x] Build a single PDF submission report.

## Existing issues outside Lab 10

- The pre-existing ESLint check still reports unused variables in `JSONLab.vue`, `FirebaseRegisterView.vue`, and `FirebaseSigninView.vue`. The application production build succeeds, and these files were not changed for Lab 10.
