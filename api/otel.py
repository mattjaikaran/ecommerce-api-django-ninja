def setup_otel():
    try:
        # lazy: optional otel extra; must stay lazy
        import os  # noqa: PLC0415

        # lazy: optional otel extra; must stay lazy
        from opentelemetry import trace  # noqa: PLC0415

        # lazy: optional otel extra; must stay lazy
        from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (  # noqa: PLC0415
            OTLPSpanExporter,
        )

        # lazy: optional otel extra; must stay lazy
        from opentelemetry.instrumentation.celery import (  # noqa: PLC0415 - lazy import; see # lazy: comment above
            CeleryInstrumentor,
        )

        # lazy: optional otel extra; must stay lazy
        from opentelemetry.instrumentation.django import (  # noqa: PLC0415 - lazy import; see # lazy: comment above
            DjangoInstrumentor,
        )

        # lazy: optional otel extra; must stay lazy
        from opentelemetry.sdk.trace import TracerProvider  # noqa: PLC0415

        # lazy: optional otel extra; must stay lazy
        from opentelemetry.sdk.trace.export import BatchSpanProcessor  # noqa: PLC0415

        provider = TracerProvider()
        endpoint = os.environ.get(
            "OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4317"
        )
        provider.add_span_processor(
            BatchSpanProcessor(OTLPSpanExporter(endpoint=endpoint))
        )
        trace.set_tracer_provider(provider)
        DjangoInstrumentor().instrument()
        CeleryInstrumentor().instrument()
    except ImportError:
        pass
