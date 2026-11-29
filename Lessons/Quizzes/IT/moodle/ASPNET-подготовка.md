# ASP.NET – кратки обяснения по темите

Към всяка тема има банка с въпроси (`ASPNET-<код>-*.xml`). Тя се играе в „Стани Отличник“ или се внася в Moodle. Обясненията към отделните въпроси са в самите въпроси: водещият ги прочита след отговора.

---

## ASP.NET Fundamentals

### F01 – Интернет и HTTP

- **Интернет** е мрежа от мрежи. Устройствата са **клиенти**, които ползват услуги, или **сървъри**, които ги предоставят. Свързваме се през ISP.
- **Протокол** е набор от правила за комуникация. Примери: IP, TCP, UDP, QUIC, HTTP, FTP, SMTP, SSH.
- **Пакети:** всяко съобщение се разделя на малки части. Те могат да пътуват по различни маршрути.
- **IP адрес:**
  - IPv4 е 32 бита, 4 числа от 0 до 255 (`192.168.10.5`);
  - IPv6 е 128 бита, 8 шестнадесетични групи по 16 бита.
- **DNS** превръща домейн (`softuni.bg`) в IP адрес.
- **TCP** е надежден: проверява, подрежда и преизпраща пакетите. **UDP** е „изпрати и забрави“: бърз, но без гаранции.
- **Модели на мрежата:** OSI има 7 слоя. TCP/IP има 4: Link → Internet → Transport → Application. HTTP е в Application слоя, върху TCP/IP.
- **Хардуер:**
  - рутер – свързва различни мрежи (ниво 3);
  - суич – в рамките на една мрежа (ниво 2);
  - хъб/повторител – ниво 1;
  - gateway – свързва мрежи с различни протоколи.
- **URL:** `протокол://хост:порт/път?query#fragment`. Портът по подразбиране е 80 за HTTP (443 за HTTPS). Fragment не се праща към сървъра.
- **HTTP заявка:** `МЕТОД /ресурс HTTP/1.1`, заглавки, празен ред, тяло (по избор).
- **Методи:**
  - GET – чете;
  - POST – създава;
  - PUT – заменя целия ресурс;
  - PATCH – частична промяна;
  - DELETE – изтрива;
  - HEAD – само заглавки.
- **HTTP отговор:** `HTTP/1.1 200 OK`, заглавки, празен ред, тяло.
- **Статус кодове:**
  - 1xx – информационни;
  - 2xx – успех (200, 201);
  - 3xx – пренасочване (301, 302, 304; заглавка `Location`);
  - 4xx – грешка на клиента (400, 401, 404, 409);
  - 5xx – грешка на сървъра (500, 503).
- **Content-Type** казва какво е съдържанието. **Content-Disposition: attachment** казва „свали като файл“.
- **HTML форми:** `action` е къде се пращат данните, `method` е как.
  - GET слага данните в URL-а. Те се кешират, остават в историята и имат ограничение за дължина.
  - POST слага данните в тялото, без тези свойства.
- **Версии на HTTP:**
  - HTTP/2 – двоични рамки, multiplexing по една TCP връзка, компресия на заглавките, server push;
  - HTTP/3 – върху QUIC (UDP).
- **Инструменти:** DevTools (таб Network), Postman, Insomnia.

### F02 – Git и документация

- **Git** е система за контрол на версиите и работи локално. **GitHub** е хостинг за хранилища и място за екипна работа.
- **Хранилище** е папка със скрита `.git`. Тя е „мозъкът“ с цялата история.
- **Поток на работа:** Working Directory → `git add` (Staging/Index) → `git commit` (локална история, HEAD) → `git push` (remote).
- **Commit** е снимка на целия проект. Съдържа автор, време, съобщение, 40-символен SHA-1 хеш и връзка към родителя.
- **Добри навици:**
  - ясни съобщения („Add Movie entity“, не „update“);
  - атомарни commit-и: една логическа промяна (тест с „и“);
  - чести commit-и като контролни точки.
- **`.gitignore`** изключва `bin/`, `obj/`, `.vs/`, `*.user`, `node_modules/` и тайните (`secrets.json`, пароли).
- **Pull преди push:** `pull` = fetch + merge, след това `push`.
- **`main`** е стабилното състояние: компилира се и минава тестовете. Често е protected и промените влизат само през Pull Request.
- **README.md** е „входната врата“ на проекта. Съдържа:
  - заглавие и описание (какъв проблем решава);
  - технологии (с версии);
  - инструкции за стартиране (`dotnet restore` → настройка на connection string → `dotnet ef database update` → `dotnet run`);
  - роли и функционалности, маршрути, снимки.
- **Коментари в кода** обясняват неочевидна логика. **Документацията** обяснява защо съществува проектът и как се ползва.

### F03 – Въведение в ASP.NET Core MVC

- **ASP.NET Core** е междуплатформена back-end framework с отворен код за C#.
  - Работи под Windows, macOS и Linux.
  - Хоства се в IIS, Nginx, Apache, Docker или самостоятелно.
  - Видове приложения: Razor Pages (прости страници), MVC (server-side HTML), Web API (REST, JSON).
  - Вградени са DI, middleware pipeline и конфигурация по среди.
- **MVC:**
  - **Model** – данни: view/binding модели за UI и domain/entity модели за базата (ORM);
  - **View** – UI, HTML шаблон;
  - **Controller** – обработва действията и избира резултата.
- **Поток на заявката:** routing → action на контролер → модел → View → HTML отговор.
- **Convention over configuration:** `/Home/About` извиква `HomeController.About()`, а `return View()` търси `Views/Home/About.cshtml`.
- **Структура на проекта:**
  - `Controllers/`, `Views/`, `Views/Shared/` (layout, partial изгледи), `Models/`;
  - `Data/` (DbContext, миграции), `Areas/`;
  - `wwwroot/` – публичните статични файлове;
  - `Program.cs`.
- **Razor:** `@израз` извежда стойност, `@{ ... }` е C# блок, всичко останало е HTML.
- **Статични файлове:** `app.UseStaticFiles()` сервира съдържанието на `wwwroot`. Само той е публичен.
  - При проблем провери пътя (`/images/x.jpg`), главните и малките букви (Linux е case-sensitive) и DevTools → Network.

### F04 – Контролери и маршрутизация

- **Routing** свързва URL с C# метод. Шаблонът по подразбиране е в `Program.cs`: `{controller=Home}/{action=Index}/{id?}`.
  - `=` задава стойност по подразбиране, `?` прави сегмента незадължителен.
  - Примери: `/` → `HomeController.Index()`, `/Products/Details/5` → `ProductsController.Details(5)`.
  - Ако няма съвпадение, отговорът е **404**.
- **Контролер** е public клас в `Controllers/`. Името му завършва на `Controller` и наследява `Controller` (за изгледи) или `ControllerBase` (за API).
- **Action** е public метод, не static. Извиква се от routing, а не директно от кода. Параметрите се попълват по име от маршрута. Един action изпълнява една задача.
- **Attribute routing:** `[Route("products/{id}")]`, `[HttpGet]`, `[HttpPost("...")]`. Дава пълен контрол върху URL-а и метода. Подходящ е за API.
- **`IActionResult`** позволява различни видове резултат:

  | Резултат | Helper | Какво връща |
  |---|---|---|
  | `ViewResult` | `View()` | HTML |
  | `JsonResult` | `Json()` | JSON |
  | `RedirectResult` | `RedirectToAction()` | пренасочване |
  | `ContentResult` | `Content()` | текст |
  | `FileResult` | `File()` | файл за сваляне |

  Статуси: `NotFound()` → 404, `BadRequest()` → 400, `Ok()` → 200.
- **Post/Redirect/Get:** след успешен POST се прави redirect. Така F5 не изпраща формата отново.

### F05 – Razor изгледи и layouts

- **View** (`.cshtml`) е само презентация: без бизнес логика и без достъп до базата.
- **Strongly-typed изглед:** `@model ProductViewModel` декларира типа, а `@Model` е самият обект. Получаваш IntelliSense и проверка при компилация.
- **Търсене на изгледа:** `Views/[Controller]/[Action].cshtml`, после `Views/Shared/[Action].cshtml`.
- **Layout** (`Views/Shared/_Layout.cshtml`) е общата обвивка. `@RenderBody()` е мястото за съдържанието на страницата.
- **`_ViewStart.cshtml`** се изпълнява преди всеки изглед и задава `Layout = "_Layout"`.
- **Секции:** в layout-а `@RenderSection("Scripts", required: false)`, в изгледа `@section Scripts { ... }`. Секциите са задължителни по подразбиране: ако изгледът не дефинира такава, има грешка.
- **Partial изглед** (`_ProductCard.cshtml`) е компонент за многократна употреба. Няма layout и не изпълнява `_ViewStart`.
  - Вмъква се с `<partial name="_ProductCard" model="item" />` или `@await Html.PartialAsync(...)`.
  - Глобалните partial-и са във `Views/Shared`, тези за един контролер – в неговата папка.
- **Добри практики:** ViewModel вместо entity, малки изгледи, partial-и. Без логика в изгледите и layout-ите, без заявки към базата, без прекален `ViewBag`/`ViewData`.

### F06 – Model Binding и валидация

- **Model binding** автоматично свързва данните от заявката с параметрите на action.
  - Източници по подразбиране: form → route → query string.
  - Изрично: `[FromQuery]`, `[FromRoute]`, `[FromForm]`, `[FromBody]` (JSON, само един на action), `[FromHeader]`, `[FromServices]` (DI).
- **Сигурност:** bind към DTO/ViewModel, не към entity (защита от overposting). `[Bind]` задава whitelist на свойствата. Пароли и флагове за администратор не се bind-ват.
- **Валидация:** client-side е за удобство, server-side е **задължителна**.
- **Data annotations:** `[Required]`, `[StringLength]`, `[EmailAddress]`, `[Compare]` (потвърждение на парола), `[Range]`, `[Phone]`, `[Url]`, `[RegularExpression]`, `[MinLength]`/`[MaxLength]`.
- **Custom валидация:**
  - собствен `ValidationAttribute` – за едно свойство;
  - `IValidatableObject` – за правила между свойства (крайна дата след начална);
  - Remote validation – AJAX проверка, например дали името е свободно.
- **ModelState** съдържа стойностите и грешките.
  - `if (!ModelState.IsValid) return View(model);`
  - Ръчна грешка: `ModelState.AddModelError("Name", "...")`. С ключ `""` грешката е за целия модел.
- **Показване на грешките:** `asp-validation-summary="All|ModelOnly|None"` за обобщение, `asp-validation-for="Email"` за едно поле.

### F06b – Слоеве, услуги и асинхронност

- **Слоеве:**
  - Presentation – контролери и изгледи, тънки;
  - Service – бизнес логика, зад интерфейси, за многократна употреба;
  - Data Access – EF Core, DbContext, репозитории.

  Поток: UI → Services → Repos → DB.
- **SoC (Separation of Concerns):** всяко парче код има една отговорност и една причина да се промени. Важи за методи, класове и проекти. „Дебел“ контролер или God клас е нарушение.
- **DI / IoC:** класът не прави `new` на зависимостите си, а ги получава отвън, обикновено през конструктора и като интерфейси.
  - Регистрация: `builder.Services.AddScoped<IProductService, ProductService>();`
- **Живот на услугите:**
  - **Transient** – нова инстанция всеки път;
  - **Scoped** – една на HTTP заявка (DbContext);
  - **Singleton** – една за цялото приложение.
- **Constructor injection:**
  - плюсове – класът сам документира зависимостите си и винаги е валиден;
  - минус – може да има много параметри.
- **Синхронен код** се изпълнява стъпка по стъпка и блокира при дълги операции. **Асинхронният** не блокира UI-а и използва много ядра, но е по-труден за дебъгване (race conditions, deadlock-ове).
- **Thread:**
  - `Start()` стартира, `Join()` чака края;
  - всяка нишка има свой call stack;
  - изключенията се хващат **вътре** в метода на нишката;
  - `lock(obj)` пази общите данни от race condition.
- **Task:**
  - създава се с `Task.Run`, `new Task` или `Task.Factory.StartNew`;
  - `Task<T>.Result` блокира, докато има резултат;
  - `task.Wait()` хвърля `AggregateException`.
- **`async`/`await`:** `async` маркира метода. `await` чака `Task` без да блокира нишката, после продължава и връща `T`.

### F07 – URL-и и изгледи

- **Части на URL-а:** `/Books/Details/5?tab=reviews` → контролер / action / route параметър (идентифицира ресурса) / query string (филтри, сортиране, страници).
- **Route constraints** (`{id:int}`, `guid`, `min`, `max`) отхвърлят невалидни URL-и още при маршрутизацията.
- **Генериране на URL:** `Url.Action()` или tag helper-и (`asp-controller`, `asp-action`, `asp-route-id`). Предпочитай ги пред твърди адреси.
- **SEO:** четими, описателни, последователни URL-и. Route сегменти вместо излишни query параметри.
- **`View()`** взима изгледа по името на action-а. **`View("Name")`** задава изгледа изрично. Търсене: `Views/{Controller}/` → `Views/Shared/`.
- **Подаване на данни към изгледа:**

  | Механизъм | Какво е | Живот |
  |---|---|---|
  | `ViewData` | речник, изисква cast | текущата заявка |
  | `ViewBag` | dynamic, без проверка при компилация | текущата заявка |
  | `TempData` | cookie/session, чете се веднъж | следващата заявка (съобщения след redirect) |
  | `@model` | strongly-typed модел | текущата заявка |

  `@model` е **предпочитаният** начин.
- **ViewModel:** един изглед – един ViewModel, само нужните данни, без entity класове. `_ViewImports.cshtml` съдържа общите `using` и tag helper-и.
- **Резултати:**
  - `ViewResult` – цяла страница с layout; `PartialViewResult` – фрагмент;
  - `JsonResult` и `FileResult` работят и в MVC.
- **`View(model)` срещу `RedirectToAction`:**
  - `View(model)` – същата заявка, URL-ът не се сменя; ползва се при грешка, за да се запази входът;
  - `RedirectToAction` – нова заявка, нов URL; ползва се при успех.
- **PRG (Post-Redirect-Get):** POST → redirect → GET. Няма повторно изпращане при F5. Съобщението за успех минава през `TempData`.

### F08 – ASP.NET Core Identity

- **Автентикация** отговаря на „кой си?“ (парола, токен, смарт карта). **Оторизация** отговаря на „какво можеш?“. Първо е автентикацията.
  - **401** = не си влязъл. **403** = нямаш права.
- **Identity** управлява потребители, роли, вход и изход, външни доставчици, GDPR. Работи с MVC, Razor Pages, Web API (JWT) и SignalR. Данните се пазят чрез EF Core.
  - Пакет: `Microsoft.AspNetCore.Identity.EntityFrameworkCore`.
- **Конфигурация:** `AddDefaultIdentity<IdentityUser>(o => { o.Password.RequireDigit = ...; o.SignIn.RequireConfirmedAccount = ...; }).AddEntityFrameworkStores<ApplicationDbContext>()`.
- **Scaffolding:** Identity е Razor Class Library. Scaffolder-ът генерира страниците (Register, Login…) в `/Areas/Identity`, за да ги промениш.
- **`UserManager<TUser>`** управлява потребителите: `CreateAsync(user, pass)` (хешира паролата), `FindByNameAsync`, `AddToRoleAsync`, `GetRolesAsync`, `GetUserAsync(User)`, `ChangePasswordAsync`.
- **`SignInManager<TUser>`** отговаря за входа: `PasswordSignInAsync(name, pass, rememberMe, lockout)` и `SignOutAsync()`.
- **Атрибути:** `[Authorize]` пуска само влезли потребители. `[AllowAnonymous]` прави изключение за конкретен action, например Login.

---

## ASP.NET Advanced

### A01 – Архитектура на проекта

- **Видове приложения:**
  - desktop – работи офлайн, но се инсталира на всеки компютър;
  - mobile – магазини за приложения, няколко платформи;
  - web – без инсталация, но иска интернет;
  - IoT.
- **MPA (Multi-Page App)** – MVC, Razor Pages. HTML се генерира на сървъра, всяко действие зарежда нова страница.
  - Плюсове: лесно SEO, една технология.
  - Минуси: тясна връзка front/back, презареждане.
- **SPA (Single-Page App)** – React, Angular, Vue или Blazor + Web API (JSON). UI работи в браузъра.
  - Плюсове: бърза навигация, back-end-ът се ползва и от мобилно приложение.
  - Минуси: SEO, тежко първо зареждане, по-трудна сигурност, две технологии.
- **Архитектури:**
  - **Монолит** – едно приложение, лесен деплой, подходящ за малки и средни проекти;
  - **SOA** – услуги с обща база, Enterprise Service Bus, SOAP/XML;
  - **Микроуслуги** – много малки, слабо свързани услуги, всяка със собствена база, независим деплой, REST/HTTP.
- **Razor Pages:** `.cshtml` + `.cshtml.cs` (PageModel = модел + action). Маршрутът идва от папката `Pages/`. Подходящ е за прости страници. MVC е за по-сложни приложения.
- **AutoMapper** премахва ръчното копиране на свойства.
  - Регистрация: `AddAutoMapper(typeof(Program))`, после `IMapper` се инжектира.
  - Мапингите се описват в `Profile` с `CreateMap<User, UserViewModel>()`.
- **Repository** капсулира достъпа до данни (`IRepository<T>`: `All()` → `IQueryable`, `Add`, `Update`, `Delete`, `SaveChangesAsync`). Отделя бизнес слоя от EF и прави кода по-лесен за тестване.
- **ORM:**
  - **EF Core** – LINQ → SQL, change tracking, unit of work, но по-бавен;
  - **Dapper** – micro-ORM, много бърз, SQL пишеш сам.
- **SQL срещу NoSQL:**
  - SQL – строга схема, стандартен език, сложни заявки;
  - NoSQL (документи, ключ-стойност, колони, графи) – динамична схема, но без стандарт и със слаба консистентност.

### A01b – Binding, изгледи, Razor, routing (задълбочено)

- **Атрибути за binding:**
  - `[BindRequired]` – грешка в ModelState, ако binding-ът не успее (по подразбиране не се хвърля грешка);
  - `[BindNever]` – никога не bind-ва;
  - `[ModelBinder]` – собствен binder;
  - `[FromBody]` – форматерът се избира по Content-Type.
- **Custom binder:** `IModelBinder.BindModelAsync` → `bindingContext.Result = ModelBindingResult.Success(model)`. Към него `IModelBinderProvider`, вмъкнат с `options.ModelBinderProviders.Insert(0, ...)`.
- **Custom валидация:**
  - наследяваш `ValidationAttribute` и override-ваш `IsValid(value, ctx)` → `ValidationResult.Success` или `new ValidationResult(msg)`;
  - или `IValidatableObject.Validate()` с `yield return`.

  Валидацията е **след** binding-а.
- **Качване на файлове:** `<form method="post" enctype="multipart/form-data">` + `IFormFile` или `List<IFormFile>` (атрибут `multiple`) → `CopyToAsync(stream)`.
- **Изтегляне на файлове:** `PhysicalFileProvider` → `GetFileInfo` → `CreateReadStream` → `File(stream, mime, name)`.
- **Razor:**

  | Синтаксис | Какво прави |
  |---|---|
  | `@x` | HTML-кодирано извеждане |
  | `@Html.Raw(x)` | без кодиране |
  | `@{ }` | C# блок |
  | `@( )` | изричен израз: `@(a/10.0)` |
  | `@:` | ред текст |
  | `@* *@` | коментар |
  | `@@` | символът @ |
  | `@using`, `@model`, `@inject` | директиви (`@inject` – DI в изглед) |

- **Специални файлове:**
  - `_Layout` – Razor рендира отвътре навън: първо изгледа, после layout-а;
  - `RenderSection(name, required)` и `IsSectionDefined()`;
  - `_ViewStart` – `Layout = null` значи без layout;
  - `_ViewImports` – `@using`, `@addTagHelper`;
  - `_ValidationScriptsPartial` – включва се в `@section Scripts`.
- **View Component:** клас, наследяващ `ViewComponent`, с `InvokeAsync()` (логика, DI, параметри) + `Views/Shared/Components/{Name}/Default.cshtml`.
  - Извикване: `@await Component.InvokeAsync("Name", new {...})` или `<vc:name>`.
  - Не обработва директно заявки. Подходящ е за меню, количка, страничен панел.
- **Tag Helpers** (`asp-*`) се предпочитат пред HTML Helpers (`@Html.TextBox…`). Собствен tag helper: наследяваш `TagHelper` и override-ваш `Process()`, регистрираш с `@addTagHelper`.
- **Routing:**
  - constraints с regex: `year = @"\d{4}"`;
  - `[Route]` на контролера и action-а се комбинират, освен ако маршрутът започва с `/`;
  - един action може да има няколко маршрута;
  - `UseStaticFiles(new StaticFileOptions { FileProvider, RequestPath })` сервира и друга папка.

### A03 – Поток на приложението, middleware и филтри

- **Жизнен цикъл на заявката:**
  1. middleware;
  2. routing;
  3. създаване на контролера;
  4. model binding и валидация;
  5. action филтри;
  6. action;
  7. result филтри;
  8. изпълнение на резултата (View engine).

  `ControllerContext` дава `HttpContext`, `RouteData`, `ModelState`, `ActionDescriptor`.
- **Среди:** Development, Staging, Production (по подразбиране е **Production**). Задават се с `ASPNETCORE_ENVIRONMENT`. Проверка: `app.Environment.IsDevelopment()`.
- **Конфигурация:** ключ-стойност от провайдъри (`appsettings.json`, env променливи, командния ред, Key Vault). Чете се през `IConfiguration` от DI: `config["Section:Key"]`.
- **Грешки:**
  - Developer Exception Page – само в Dev;
  - `UseExceptionHandler("/Home/Error")` + `UseHsts()` – в продукция;
  - `UseStatusCodePages()`, `…WithRedirects` и `…WithReExecute` – страници за кодове като 404;
  - в MVC още exception филтри и ModelState.
- **Middleware** е верига от request delegates. Всеки работи преди и след `await next()` или прекъсва веригата (short-circuit).
  - `Use` – верига; `Run` – краен; `Map` – разклонение по път.
  - Клас middleware: конструктор с `RequestDelegate next`, метод `InvokeAsync(HttpContext, услуги...)`, включва се с `app.UseMiddleware<T>()`.
  - **Редът е важен**: заявката минава в реда на регистрация, отговорът – в обратен.
- **Вградени middleware:** Authentication, Authorization, CORS, HTTPS Redirection, HSTS, Static Files, Session, Response Caching, Response Compression, Rewriter, WebSockets.
- **Филтри** работят само в MVC, около action-ите. Ред:
  1. **Authorization**;
  2. **Resource**;
  3. **Action** (`OnActionExecuting` / `OnActionExecuted`; async: `OnActionExecutionAsync(ctx, next)`);
  4. **Result**.

  **Exception** филтрите са за необработени грешки.
  - Регистрация: глобално с `options.Filters.Add(...)` или като атрибут (`ActionFilterAttribute`, `ResultFilterAttribute`…).
  - DI във филтър-атрибут: `[ServiceFilter(typeof(X))]` (X е регистриран в DI) или `[TypeFilter(typeof(X))]` (създава се с ObjectFactory).

### A05 – Web API

- **JSON** (`application/json`) е кратък, четим и бърз, но няма схеми. **XML** (`application/xml`, `text/xml`) има схеми и namespace-и. Ползва се в SOA/WCF, в конфигурацията на .NET и в Office.
- **AJAX** не е език, а техника: асинхронна HTTP заявка от страницата, без презареждане (`XMLHttpRequest` или `fetch` + DOM). Най-често пренася JSON.
  - Готов успешен отговор: `readyState == 4 && status == 200`.
  - jQuery: `$.ajax().done().fail()`, `$.get`, `$.getJSON`, `$.post`, `.load()`. Селектори `$('.cls')`, `$('#id')`.
- **API** е договор между компоненти. **Web услуга** е API през мрежата (REST, GraphQL, gRPC, SOAP). Всички web услуги са API, но не обратното.
- **API контролер:** `[ApiController]` + `[Route("api/[controller]")]` + наследява `ControllerBase` (без изгледи).
- **`[ApiController]` дава автоматично:**
  - 400 при невалиден ModelState;
  - извеждане на източника: сложен тип → `[FromBody]`, прост → `[FromQuery]` или `[FromRoute]`;
  - multipart за `[FromForm]`;
  - задължително attribute routing;
  - **ProblemDetails** при грешки (`type`, `title`, `status`, `traceId`).

  Изключва се с `ConfigureApiBehaviorOptions(...)`.
- **Какво връща action-ът:**
  - конкретен тип;
  - `IActionResult` + `[ProducesResponseType]` (само документира);
  - **`ActionResult<T>`** (препоръчително): `return product;` или `return NotFound();`.
- **Angular:** SPA framework от Google, на TypeScript, с йерархия от компоненти (без `$scope`).

### A06 – Сигурност на уеб приложенията

- **XSS** е вмъкнат скрипт, който се изпълнява при другите потребители. Може да открадне cookies или storage и да действа от тяхно име.
  - Razor **кодира** изхода от `@` автоматично. Опасно е `@Html.Raw`.
  - Енкодери: `HtmlEncoder`, `JavaScriptEncoder`, `UrlEncoder` (`@inject`), `WebUtility.HtmlEncode`.
  - Когато HTML от потребителя е позволен: **HtmlSanitizer**.
- **SQL injection** е вход, който става SQL код: `' OR '1'='1`, `'; INSERT ... --`.
  - Защита: **параметризирани заявки**, LINQ/EF (не `FromSqlRaw` с `+`), акаунт към базата без админ права, без тайни в чист текст, кратки съобщения за грешка.
- **CSRF** е чужд сайт, който кара браузъра на влезлия потребител да изпрати заявка с неговите cookies.
  - Защита: **anti-forgery token** – `<form>` tag helper-ът добавя скрито поле, а `[ValidateAntiForgeryToken]` или `[AutoValidateAntiforgeryToken]` (action, контролер или глобално) го проверява.
  - Още: `SameSite=Strict`, повторно потвърждение при чувствителни действия.
- **Parameter tampering** е промяна на query, тяло, cookie, заглавки или скрити полета (например чуждо id в URL).
  - Защита: проверка на сървъра, че ресурсът е на текущия потребител, и валидация на всичко.
- **Same-Origin Policy и CORS:**
  - origin = схема + хост + порт;
  - браузърът блокира cross-origin заявките;
  - **CORS** позволява на сървъра изрично да разреши някои от тях (preflight `OPTIONS` → `Access-Control-Allow-Origin`);
  - в кода: `AddCors()` + `app.UseCors(p => p.WithOrigins(...))` или `[EnableCors("Policy")]` / `[DisableCors]`.
- **Други заплахи:** MITM (винаги HTTPS), DoS и brute force, твърде подробни грешки, стар софтуер. Справка: OWASP Top 10.

### A08 – Identity за напреднали

- **Разширяване на потребителя:** `ApplicationUser : IdentityUser` с допълнителни полета. После миграция и навсякъде `ApplicationUser`.
- **Пълен контрол:** `AddIdentity<TUser, TRole>().AddEntityFrameworkStores<...>().AddDefaultTokenProviders()`. Пътищата се задават с `ConfigureApplicationCookie(o => { o.LoginPath, o.LogoutPath, o.AccessDeniedPath })`.
- **Claim** е твърдение име-стойност за потребителя. Ролите са claims, но не всички claims са роли.
  - Политики: `AddAuthorization(o => o.AddPolicy("EmployeeOnly", p => p.RequireClaim("EmployeeNumber")))` + `[Authorize(Policy = "EmployeeOnly")]`.
- **Роли:**
  - включват се с `.AddRoles<IdentityRole>()`;
  - `roleManager.RoleExistsAsync`, `userManager.AddToRoleAsync`;
  - `[Authorize(Roles = "A, B")]` = A **или** B; няколко атрибута = всички;
  - в кода: `User.IsInRole("Admin")`.
- **Areas** делят голямо приложение на модули (Admin, Blog). Маршрут: `{area:exists}/{controller=Home}/{action=Index}/{id?}`, атрибут `[Area("Admin")]`.
- **Видове автентикация:**
  - cookie (Identity, по подразбиране);
  - Windows (интранет, AD);
  - cloud (външна платформа);
  - JWT (REST API).
- **Social login** (Google и др.): регистрираш приложение при доставчика и получаваш App ID + Secret (не ги слагай в кода). Входът минава през `/Identity/Account/ExternalLogin`.
- **JWT** (RFC 7519) е `header.payload.signature` в Base64Url. Подписът (`HMACSHA256` с тайния ключ) пази от промяна, но payload-ът **не е скрит**.
  - Stateless: изпраща се в `Authorization: Bearer <token>` и има срок (`exp`).
  - Пакет `Microsoft.AspNetCore.Authentication.JwtBearer`: `AddAuthentication(...).AddJwtBearer(o => o.TokenValidationParameters = { ValidIssuer, ValidAudience, IssuerSigningKey })`.
  - Генериране: `JwtSecurityToken(...)` + `JwtSecurityTokenHandler().WriteToken()`.
  - Нужни са `UseAuthentication()` и `UseAuthorization()`.

### A11 – Тестване

- **Нива на тестване:**
  - **unit** – един компонент изолирано;
  - **component**;
  - **integration** – няколко компонента заедно;
  - **system/E2E**.

  Още видове: regression (бъгът да не се върне), acceptance (от клиента/QA), load/stress, security.
- **Code-first** е бърз, но тестовете следват кода. **TDD** (тестове първо) дава по-добро покритие, но бавен старт.
- **AAA:** Arrange → Act → Assert. Не тествай вграденото в ASP.NET Core, а **своята** логика.
- **NUnit:**
  - `[TestFixture]` (клас), `[Test]` (метод);
  - `[SetUp]` / `[TearDown]` – преди и след **всеки** тест;
  - `[OneTimeSetUp]` / `[OneTimeTearDown]` – веднъж за класа;
  - `Assert.AreEqual(exp, act)`, `Assert.That(x, Is.InRange(a, b))`, `Does.Contain`, `Assert.IsEmpty`, съобщение за диагностика.

  За сравнение: MSTest ползва `[TestClass]`/`[TestMethod]`, xUnit ползва `[Fact]`/`[Theory]`.
- **Mocking (Moq):** фалшива имплементация на интерфейс.
  - `var m = new Mock<IService>(); m.Setup(x => x.Get(100)).Returns("Declined");`
  - `m.Object` се подава на тествания клас, `m.VerifyAll()` проверява извикванията.
- **In-memory база:** `UseInMemoryDatabase("name")` (пакет `Microsoft.EntityFrameworkCore.InMemory`). Тестови данни в `[SetUp]`, истинската база не се пипа.
- **Integration тестове** ползват вградения тестов сървър/хост и HTTP клиент: заявка → отговор → проверка на статуса и съдържанието.
- **Selenium** автоматизира браузъра (WebDriver, ChromeDriver; пакети `Selenium.WebDriver` и `Selenium.Support`) за E2E и SPA тестове. **MyTested.AspNetCore.Mvc** е fluent библиотека за тестване на контролери.

### A12 – Допълнителни теми (host, логване, кеш, сесии, производителност, SEO, GDPR)

- **Host:** `WebApplication.CreateBuilder(args)` настройва Kestrel, конфигурацията, логването и content root. `Build()` връща `WebApplication`, `Run()` го стартира. От .NET 6 всичко е в `Program.cs`.
- **Логване:**
  - `ILogger` пише съобщенията, `ILoggerFactory` създава logger-ите, `ILoggerProvider` решава къде отиват (конзола, файл…);
  - инжектира се `ILogger<T>` и се вика `LogInformation` / `LogError`;
  - нива: **Trace < Debug < Information < Warning < Error < Critical**;
  - минималното ниво е в `appsettings.json` → `Logging:LogLevel:Default`.
- **Кеш** е за данни, които се четат често, а се променят рядко.
  - `IMemoryCache` – паметта на един сървър (`AddMemoryCache`, `TryGetValue`, `Set`, `SlidingExpiration`).
  - `IDistributedCache` – споделен между сървъри (SQL Server, Redis).
  - `<cache expires-after|expires-on|expires-sliding>` кешира част от изгледа.
  - HTTP кеш: `AddResponseCaching` + `UseResponseCaching` + `[ResponseCache(Duration=…)]` (заглавка `Cache-Control`).
- **Session:**
  - уникален Session ID на клиента, данни в кеш, временни;
  - `AddDistributedMemoryCache` + `AddSession(o => { IdleTimeout; Cookie.HttpOnly = true })` + `app.UseSession()`;
  - пази `string`/`byte[]`, обектите се сериализират в JSON.
- **TempData:** живее, докато не бъде прочетено. `Keep()` и `Peek()` четат, без да изтриват. По подразбиране е в cookie, по избор в session. Основната употреба е **PRG**: POST → redirect → GET.
- **Производителност:**
  - първо **измервай** (Application Insights, профайлър) и започни от най-бавното;
  - компресия, по-малко заявки, HTTP/2, минифициране;
  - CSS в `<head>`, JS накрая;
  - кеш, CDN.
- **SEO:** уникално съдържание, смислени URL-и, уникални title и description, бърз и обходим сайт, качествени външни връзки.
- **GDPR** (ЕС) дава права на потребителите: информираност, достъп, корекция, **изтриване**, ограничаване на обработването, преносимост, възражение, защита при автоматизирани решения.

### A14 – SignalR

- **Приложения в реално време:** чат, игри, търгове, борси, табла, известия. Сървърът праща данни, без да е питан, и комуникацията е двупосочна.
- **Техники:**

  | Техника | Как работи | Плюсове / минуси |
  |---|---|---|
  | Short polling | AJAX на интервали | просто, но със закъснение и излишен трафик |
  | Long polling | сървърът държи заявката отворена до новите данни | без закъснение, но по-сложно и тежко |
  | SSE | сървър → клиент по HTTP | еднопосочно |
  | WebSocket | full-duplex по една TCP връзка, `ws://` / `wss://`, започва с HTTP handshake | двупосочно |

- **RPC** е извикване на процедура в друг процес. Името и параметрите се сериализират, резултатът се връща.
- **SignalR** е библиотека за реално време.
  - Сама избира транспорт: **WebSockets → SSE → Long Polling**.
  - Сериализация: JSON или **MessagePack** (двоичен, по-малък).
  - Мащабиране: Azure SignalR Service.
- **Hub** (наследява `Hub`) е мястото, през което клиентът и сървърът си викат методите.
  - `Clients.All`, `Clients.Caller`, `Clients.Others`, `Clients.Group(...)`, `.SendAsync("Method", args)`.
  - `Groups.AddToGroupAsync(Context.ConnectionId, "g")`.
  - `Context` дава `ConnectionId`, `UserIdentifier`, `User`, `Items`. Събития: `OnConnectedAsync` и `OnDisconnectedAsync`.
- **Hub-овете са transient:** не пази състояние в свойства на класа. Винаги ползвай `await`.
- **Настройка:** `builder.Services.AddSignalR()` + `app.MapHub<ChatHub>("/chatHub")`.
- **JS клиент:** `new signalR.HubConnectionBuilder().withUrl("/chatHub").build()` → `connection.on("ReceiveMessage", …)` → `start()` → `invoke("SendMessage", …)`.

### A15 – Azure, деплой и CI

- **Docker** е виртуализация на ниво ОС. **Image** е изпълним пакет, а при стартиране става **контейнер**. Контейнерите са изолирани, споделят ядрото на ОС, по-леки са от VM и работят еднакво навсякъде.
- **Azure** е облак с три модела:
  - **IaaS** – инфраструктура (VM);
  - **PaaS** – платформа (App Service);
  - **SaaS** – готов софтуер.
- **Azure App Service** е PaaS хостинг за уеб приложения: автоматично мащабиране, висока достъпност, Windows/Linux, деплой от GitHub, Azure DevOps или Git.
- **Application Insights** (APM) следи живото приложение: заявки, време за отговор, грешки, изключения, зависимости, страници, потребители. Работи и извън Azure.
- **Деплой** е всичко, което прави системата достъпна: конфигурация, тестове, инсталиране, издаване, обновяване, версии.
- **DevOps** обединява Dev и Ops: code → build → test → deliver → monitor, с автоматизация (CI/CD).
- **Azure DevOps:**
  - **Boards** – Agile, Kanban, спринтове;
  - **Repos** – частни Git хранилища, pull requests, branch политики;
  - **Pipelines** – CI/CD за всякакъв език и облак;
  - **Test Plans** – ръчно и exploratory тестване;
  - **Artifacts** – NuGet, npm, Maven пакети;
  - Extensions Marketplace.
- **Gitflow:**
  - `master` – продукция;
  - `dev` – интеграция, feature клоновете влизат там с PR;
  - `release` клон – прави се от `dev` за издание.
