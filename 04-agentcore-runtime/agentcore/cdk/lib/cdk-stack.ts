import {
  AgentCoreApplication,
  type AgentCoreApplicationProps,
} from "@aws/agentcore-cdk";
import { Stack, type StackProps } from "aws-cdk-lib";
import { Construct } from "constructs";
import * as dynamodb from "aws-cdk-lib/aws-dynamodb";

export interface AgentCoreStackProps extends StackProps {
  application: AgentCoreApplicationProps;
}

export class AgentCoreStack extends Stack {
  public readonly application: AgentCoreApplication;

  constructor(scope: Construct, id: string, props: AgentCoreStackProps) {
    super(scope, id, props);

    this.application = new AgentCoreApplication(
      this,
      "Application",
      props.application,
    );

    const operationalTable = dynamodb.Table.fromTableName(
      this,
      "OpsAgentDataset",
      "ai-ops-agent-lab-operational-dataset",
    );

    operationalTable.grant(
      this.application.runtime("ops_agent"),
      "dynamodb:GetItem",
      "dynamodb:Query",
    );
  }
}
