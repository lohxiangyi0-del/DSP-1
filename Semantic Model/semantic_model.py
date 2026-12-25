from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Column:
    name: str
    dtype: str
    is_pk: bool = False
    is_fk: bool = False
    references: Optional[str] = None  # e.g., "dim_subscriber.subscriber_id"


@dataclass
class SemanticTable:
    name: str
    role: str
    columns: List[Column]
    grain: str
    description: str = ""

    def pk_columns(self) -> List[str]:
        return [c.name for c in self.columns if c.is_pk]

    def fk_map(self) -> Dict[str, str]:
        return {c.name: c.references for c in self.columns if c.is_fk and c.references}


@dataclass(frozen=True)
class Relationship:
    from_table: str
    from_col: str
    to_table: str
    to_col: str
    cardinality: str = "N:1"


@dataclass
class SemanticModel:
    name: str
    schema_type: str
    tables: Dict[str, SemanticTable] = field(default_factory=dict)
    relationships: List[Relationship] = field(default_factory=list)
    metrics: Dict[str, str] = field(default_factory=dict)

    def add_table(self, table: SemanticTable) -> None:
        self.tables[table.name] = table

    def add_relationship(self, rel: Relationship) -> None:
        self.relationships.append(rel)

    def validate(self) -> List[str]:
        issues: List[str] = []
        for rel in self.relationships:
            if rel.from_table not in self.tables:
                issues.append(f"Missing source table: {rel.from_table}")
            if rel.to_table not in self.tables:
                issues.append(f"Missing target table: {rel.to_table}")
        return issues


def build_telco_churn_semantic_model() -> SemanticModel:
    model = SemanticModel(
        name="Telco_Analytics_V3",
        schema_type="Star & Snowflake Layer",
    )

    model.add_table(SemanticTable(
        name="dim_geography",
        role="Dimension Table",
        grain="geo_id",
        columns=[
            Column("geo_id", "text", is_pk=True),
            Column("state", "text"),
            Column("region", "text"),
            Column("area_type", "text"),
        ],
    ))

    model.add_table(SemanticTable(
        name="dim_subscriber",
        role="Dimension Table",
        grain="subscriber_id",
        columns=[
            Column("subscriber_id", "text", is_pk=True),
            Column("age_band", "text"),
            Column("gender", "text"),
            Column("income_band", "text"),
            Column("has_dependents", "text"),
            Column("acquisition_channel", "text"),
            Column("join_date", "date"),
            Column("geo_id", "text", is_fk=True, references="dim_geography.geo_id"),
            Column("payment_method", "text"),
            Column("paperless_billing", "text"),
            Column("phone_service", "text"),
        ],
    ))

    model.add_table(SemanticTable(
        name="dim_date",
        role="Dimension Table",
        grain="snapshot_month",
        columns=[
            Column("snapshot_month", "date", is_pk=True),
            Column("year", "int"),
            Column("quarter", "int"),
            Column("month_num", "int"),
            Column("month_name", "text"),
            Column("year_month", "text"),
            Column("data_split", "text"),
            Column("is_labeled_month", "bool"),
            Column("festive_event", "text"),
            Column("is_monsoon_season", "bool"),
        ],
    ))

    model.add_table(SemanticTable(
        name="dim_plan",
        role="Dimension Table",
        grain="plan_id",
        columns=[
            Column("plan_id", "text", is_pk=True),
            Column("plan_name", "text"),
            Column("internet_service", "text"),
            Column("contract_type", "text"),
            Column("base_price_rm", "decimal"),
            Column("advertised_speed_mbps", "int"),
            Column("contract_term_months", "int"),
        ],
    ))

    model.add_table(SemanticTable(
        name="dim_segment",
        role="Dimension Table",
        grain="subscriber_segment",
        columns=[
            Column("subscriber_segment", "text", is_pk=True),
            Column("segment_priority", "int"),
            Column("segment_rule", "text"),
            Column("segment_description", "text"),
        ],
    ))

    model.add_table(SemanticTable(
        name="fact_subscription_snapshot",
        role="Fact Table",
        grain="snapshot_id (subscriber_id + snapshot_month)",
        description="Central hub connecting conformed dimensions and satellite facts.",
        columns=[
            Column("snapshot_id", "text", is_pk=True),
            Column("subscriber_id", "text", is_fk=True, references="dim_subscriber.subscriber_id"),
            Column("snapshot_month", "date", is_fk=True, references="dim_date.snapshot_month"),
            Column("plan_id", "text", is_fk=True, references="dim_plan.plan_id"),
            Column("subscriber_segment", "text", is_fk=True, references="dim_segment.subscriber_segment"),
            Column("tenure_months", "int"),
            Column("months_to_contract_end", "int"),
            Column("addon_count", "int"),
            Column("tickets_last_month", "int"),
            Column("tickets_last_3m", "int"),
            Column("late_payments_last_3m", "int"),
            Column("label_available", "bool"),
            Column("churn_next_3m", "bool"),
        ],
    ))

    model.add_table(SemanticTable(
        name="fact_billing",
        role="Fact Table",
        grain="snapshot_id",
        columns=[
            Column("snapshot_id", "text", is_pk=True, is_fk=True, references="fact_subscription_snapshot.snapshot_id"),
            Column("monthly_charge_rm", "decimal"),
            Column("charge_change_vs_3m_ago_rm", "decimal"),
            Column("discount_rm", "decimal"),
            Column("arpu_rm", "decimal"),
            Column("total_charges_rm", "decimal"),
            Column("late_payment_flag", "int"),
            Column("days_late", "int"),
        ],
    ))

    model.add_table(SemanticTable(
        name="fact_usage",
        role="Fact Table",
        grain="snapshot_id",
        columns=[
            Column("snapshot_id", "text", is_pk=True, is_fk=True, references="fact_subscription_snapshot.snapshot_id"),
            Column("data_usage_gb", "decimal"),
            Column("usage_change_vs_prev_3m", "decimal"),
            Column("voice_minutes", "int"),
            Column("app_logins", "int"),
            Column("streaming_hours", "decimal"),
        ],
    ))

    model.add_table(SemanticTable(
        name="fact_churn_scores",
        role="ML Fact Table",
        grain="snapshot_id + model_version",
        columns=[
            Column("snapshot_id", "text", is_pk=True, is_fk=True, references="fact_subscription_snapshot.snapshot_id"),
            Column("model_version", "text"),
            Column("prediction_horizon_months", "int"),
            Column("churn_probability", "decimal"),
            Column("risk_band", "text"),
            Column("training_period_end", "date"),
            Column("scored_at", "datetime"),
        ],
    ))

    model.add_table(SemanticTable(
        name="fact_network",
        role="Environmental Fact",
        grain="geo_id + snapshot_month",
        columns=[
            Column("geo_id", "text", is_pk=True, is_fk=True, references="dim_geography.geo_id"),
            Column("snapshot_month", "date", is_pk=True, is_fk=True, references="dim_date.snapshot_month"),
            Column("avg_speed_mbps", "decimal"),
            Column("latency_ms", "decimal"),
            Column("dropped_session_pct", "decimal"),
            Column("outage_hours", "decimal"),
            Column("competitor_promo_index", "decimal"),
        ],
    ))

    model.add_table(SemanticTable(
        name="fact_churn_event",
        role="Outcome Fact Table",
        grain="churn_event_id",
        columns=[
            Column("churn_event_id", "text", is_pk=True),
            Column("subscriber_id", "text", is_fk=True, references="dim_subscriber.subscriber_id"),
            Column("churn_month", "date"),
            Column("churn_reason", "text"),
            Column("last_snapshot_id", "text", is_fk=True, references="fact_subscription_snapshot.snapshot_id"),
        ],
    ))

    relationships = [
        Relationship("dim_subscriber", "geo_id", "dim_geography", "geo_id"),
        Relationship("fact_subscription_snapshot", "subscriber_id", "dim_subscriber", "subscriber_id"),
        Relationship("fact_subscription_snapshot", "snapshot_month", "dim_date", "snapshot_month"),
        Relationship("fact_subscription_snapshot", "plan_id", "dim_plan", "plan_id"),
        Relationship("fact_subscription_snapshot", "subscriber_segment", "dim_segment", "subscriber_segment"),
        Relationship("fact_billing", "snapshot_id", "fact_subscription_snapshot", "snapshot_id", "1:1"),
        Relationship("fact_usage", "snapshot_id", "fact_subscription_snapshot", "snapshot_id", "1:1"),
        Relationship("fact_churn_scores", "snapshot_id", "fact_subscription_snapshot", "snapshot_id", "N:1"),
        Relationship("fact_network", "geo_id", "dim_geography", "geo_id"),
        Relationship("fact_network", "snapshot_month", "dim_date", "snapshot_month"),
        Relationship("fact_churn_event", "subscriber_id", "dim_subscriber", "subscriber_id"),
        Relationship("fact_churn_event", "last_snapshot_id", "fact_subscription_snapshot", "snapshot_id"),
    ]
    for rel in relationships:
        model.add_relationship(rel)

    model.metrics = {
        "active_subscribers": "COUNT(DISTINCT fact_subscription_snapshot.subscriber_id)",
        "churn_rate_3m": "AVG(CAST(fact_subscription_snapshot.churn_next_3m AS FLOAT))",
        "avg_arpu_rm": "AVG(fact_billing.arpu_rm)",
        "high_risk_share": "AVG(CASE WHEN fact_churn_scores.risk_band = 'High' THEN 1.0 ELSE 0.0 END)",
        "outage_hours_total": "SUM(fact_network.outage_hours)",
    }

    return model


def to_mermaid_erd(model: SemanticModel) -> str:
    lines = ["erDiagram"]
    for rel in model.relationships:
        card = "||--||" if rel.cardinality == "1:1" else "}o--||"
        lines.append(f'    {rel.from_table} {card} {rel.to_table} : "{rel.from_col}"')
    return "\n".join(lines)


if __name__ == "__main__":
    semantic_model = build_telco_churn_semantic_model()
    errors = semantic_model.validate()
    print(f"Model: {semantic_model.name} | Tables: {len(semantic_model.tables)} | Issues: {errors}")
    print("\n--- Mermaid ERD ---")
    print(to_mermaid_erd(semantic_model))