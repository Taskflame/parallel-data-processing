# Stage 1: build runnable jar
FROM gradle:8.14-jdk21 AS build
WORKDIR /app
COPY . .
RUN gradle clean jar --no-daemon

# Stage 2: run the app
FROM eclipse-temurin:21-jre
WORKDIR /app
COPY --from=build /app/build/libs/app.jar app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]